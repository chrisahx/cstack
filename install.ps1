# Install or update cstack for the current Windows user (PowerShell 5.1+).
# The script block keeps preferences and variables local when invoked with iex.
& {
    $ErrorActionPreference = 'Stop'
    Set-StrictMode -Version Latest
    $ProgressPreference = 'SilentlyContinue'
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    $workDir = $null
    $phase = 'preparation'

    function Download([string] $Url, [string] $Destination) {
        Invoke-WebRequest -UseBasicParsing -Uri $Url -OutFile $Destination
    }

    function Get-CodeHealthVersion([string] $Executable) {
        if (-not $Executable) { return $null }
        try {
            $output = & $Executable --version 2>$null
            if ($LASTEXITCODE -eq 0 -and "$output" -match '(\d+\.\d+\.\d+)') {
                return [version] $Matches[1]
            }
        } catch { }
        return $null
    }

    try {
        if ($env:OS -ne 'Windows_NT') { throw 'Use install.sh on Linux or macOS.' }
        $architecture = $env:PROCESSOR_ARCHITEW6432
        if (-not $architecture) { $architecture = $env:PROCESSOR_ARCHITECTURE }
        $arch = switch ($architecture) {
            'AMD64' { 'x64' }
            'ARM64' { 'arm64' }
            default { throw "Unsupported Windows architecture: $architecture" }
        }
        $agentDir = if ($env:PI_CODING_AGENT_DIR) { $env:PI_CODING_AGENT_DIR } else { Join-Path $HOME '.pi\agent' }
        $binDir = if ($env:CODEHEALTH_INSTALL_DIR) { $env:CODEHEALTH_INSTALL_DIR } else { Join-Path $HOME '.local\bin' }
        $workDir = Join-Path ([IO.Path]::GetTempPath()) ('cstack-' + [guid]::NewGuid().ToString('N'))
        New-Item -ItemType Directory -Path $workDir | Out-Null

        $phase = 'stack download'
        Write-Host 'Downloading cstack (main)...'
        $stackZip = Join-Path $workDir 'cstack.zip'
        Download 'https://github.com/chrisahx/cstack/archive/refs/heads/main.zip' $stackZip
        Expand-Archive -LiteralPath $stackZip -DestinationPath $workDir
        $sourceDir = Join-Path $workDir 'cstack-main\pi-agent'
        foreach ($kind in 'prompts', 'agents', 'skills') {
            $source = Join-Path $sourceDir $kind
            if (-not (Test-Path -LiteralPath $source -PathType Container)) {
                throw "Downloaded stack is missing pi-agent/$kind."
            }
            if (@(Get-ChildItem -LiteralPath $source -Force).Count -eq 0) {
                throw "Downloaded pi-agent/$kind is empty."
            }
        }

        $phase = 'CodeHealth installation/update'
        $release = Invoke-RestMethod -Uri 'https://api.github.com/repos/chrisahx/codehealth/releases/latest'
        $tag = $release.tag_name
        if ($tag -notmatch '^v(\d+\.\d+\.\d+)$') { throw 'Cannot determine the latest stable CodeHealth version.' }
        $latest = [version] $Matches[1]
        # Keep the complete native bundle together; never copy only the executable.
        $toolDir = Join-Path $binDir 'codehealth'
        $executable = Join-Path $toolDir 'codehealth.exe'
        $current = Get-CodeHealthVersion $executable
        if (-not $current) {
            $existing = Get-Command codehealth -CommandType Application -ErrorAction SilentlyContinue
            if ($existing) { $current = Get-CodeHealthVersion $existing.Source }
        }
        if (-not $current -or $current -lt $latest) {
            $assetName = "codehealth-$tag-win-$arch.zip"
            $assets = @($release.assets | Where-Object { $_.name -eq $assetName })
            $checksums = @($release.assets | Where-Object { $_.name -eq 'SHA256SUMS' })
            if ($assets.Count -ne 1 -or $checksums.Count -ne 1) {
                throw "CodeHealth $tag has no usable Windows $arch bundle/checksums."
            }
            $archive = Join-Path $workDir $assetName
            $checksumFile = Join-Path $workDir 'SHA256SUMS'
            Download $assets[0].browser_download_url $archive
            Download $checksums[0].browser_download_url $checksumFile
            $pattern = '^([a-fA-F0-9]{64})\s+\*?' + [regex]::Escape($assetName) + '$'
            $entries = @(Get-Content -LiteralPath $checksumFile | Where-Object { $_ -match $pattern })
            if ($entries.Count -ne 1) { throw "Missing or duplicate checksum for $assetName." }
            $null = $entries[0] -match $pattern
            if ((Get-FileHash -LiteralPath $archive -Algorithm SHA256).Hash -ne $Matches[1]) {
                throw 'CodeHealth checksum mismatch; existing installation unchanged.'
            }

            Add-Type -AssemblyName System.IO.Compression.FileSystem
            $zip = [IO.Compression.ZipFile]::OpenRead($archive)
            try {
                $seen = @{}
                foreach ($entry in $zip.Entries) {
                    $name = $entry.FullName
                    if ($name -notmatch '^(codehealth\.exe|LICENSE|(?:lib)?tree-sitter(?:-[a-z0-9-]+)?\.dll)$' -or $seen.ContainsKey($name)) {
                        throw "Unexpected or duplicate CodeHealth archive entry: $name"
                    }
                    $seen[$name] = $true
                }
                foreach ($required in 'codehealth.exe', 'LICENSE') {
                    if (-not $seen.ContainsKey($required)) { throw "CodeHealth bundle is missing $required." }
                }
                if (-not ($seen.ContainsKey('tree-sitter.dll') -or $seen.ContainsKey('libtree-sitter.dll'))) {
                    throw 'CodeHealth bundle is missing the Tree-sitter native library.'
                }
                if (-not ($seen.ContainsKey('tree-sitter-c-sharp.dll') -or $seen.ContainsKey('libtree-sitter-c-sharp.dll'))) {
                    throw 'CodeHealth bundle is missing the C# native library.'
                }
            } finally { $zip.Dispose() }
            $staged = Join-Path $workDir 'codehealth-staged'
            Expand-Archive -LiteralPath $archive -DestinationPath $staged
            $stagedExe = Join-Path $staged 'codehealth.exe'
            if ((Get-CodeHealthVersion $stagedExe) -ne $latest) { throw 'CodeHealth version validation failed.' }
            'class Example { int Answer() => 42; }' | & $stagedExe analyze --language csharp --format json | Out-Null
            if ($LASTEXITCODE -ne 0) { throw 'CodeHealth C# native-library validation failed.' }

            New-Item -ItemType Directory -Path $binDir -Force | Out-Null
            $backup = Join-Path $binDir ('codehealth-backup-' + [guid]::NewGuid().ToString('N'))
            $hadPrevious = Test-Path -LiteralPath $toolDir
            if ($hadPrevious) { Move-Item -LiteralPath $toolDir -Destination $backup }
            try {
                Move-Item -LiteralPath $staged -Destination $toolDir
            } catch {
                if ($hadPrevious) { Move-Item -LiteralPath $backup -Destination $toolDir }
                throw
            }
            if ($hadPrevious) { Remove-Item -LiteralPath $backup -Recurse -Force }
            Write-Host "Installed CodeHealth $tag to $toolDir"
        } else {
            Write-Host "CodeHealth $current is already current (latest: $tag)."
        }

        $phase = 'Pi configuration copy'
        foreach ($kind in 'prompts', 'agents', 'skills') {
            $destination = Join-Path $agentDir $kind
            New-Item -ItemType Directory -Path $destination -Force | Out-Null
            Get-ChildItem -LiteralPath (Join-Path $sourceDir $kind) -Force | ForEach-Object {
                Copy-Item -LiteralPath $_.FullName -Destination $destination -Recurse -Force
            }
        }
        Write-Host "Installed/updated cstack in $agentDir"
        Write-Host 'Restart Pi or use /reload. Agent definitions require a compatible subagent extension.'
        if ((Test-Path -LiteralPath $executable) -and ($env:PATH -split ';') -notcontains $toolDir) {
            Write-Host "For CodeHealth, add this directory to your user PATH if needed: $toolDir"
        }
    } catch {
        throw "cstack failed during ${phase}; earlier steps may have completed. $($_.Exception.Message)"
    } finally {
        if ($workDir -and (Test-Path -LiteralPath $workDir)) {
            Remove-Item -LiteralPath $workDir -Recurse -Force
        }
    }
}

param([string]$GameFolder)
$ErrorActionPreference = 'Stop'
$filename = '@PAK@'
$hash = '@HASH@'
$pattern = '@OLD@'
$source = Join-Path $PSScriptRoot $filename
function Get-UtsDigest([string]$Path) {
    $sha = [Security.Cryptography.SHA256]::Create()
    try { return [BitConverter]::ToString($sha.ComputeHash([IO.File]::ReadAllBytes($Path))).Replace('-','') }
    finally { $sha.Dispose() }
}
function Test-UtsFolder([string]$Folder) {
    return ($Folder -and (Test-Path -LiteralPath (Join-Path $Folder 'UnderTheSandREDUX\Content\Paks\UnderTheSandREDUX-WindowsNoEditor.pak') -PathType Leaf))
}
if ((Get-UtsDigest $source) -ne $hash) { throw 'Damaged PAK. Extract the complete ZIP again.' }
if (!$GameFolder) {
    foreach ($drive in Get-PSDrive -PSProvider FileSystem) {
        foreach ($path in 'SteamLibrary\steamapps\common\UNDER the SAND','Program Files (x86)\Steam\steamapps\common\UNDER the SAND') {
            $candidate = Join-Path $drive.Root $path
            if (Test-UtsFolder $candidate) { $GameFolder = $candidate; break }
        }
        if ($GameFolder) { break }
    }
    $choice = Read-Host "Enter the UNDER the SAND folder or press Enter for [$GameFolder]"
    if ($choice) { $GameFolder = $choice.Trim().Trim('"') }
}
if (!(Test-UtsFolder $GameFolder)) { throw 'Select the game folder containing UnderTheSandREDUX.' }
if (Get-Process -Name 'UnderTheSandREDUX*' -ErrorAction SilentlyContinue) { throw 'Close UNDER the SAND before installing.' }
$content = Join-Path $GameFolder 'UnderTheSandREDUX\Content'
$paks = Join-Path $content 'Paks'
$files = @(Get-ChildItem -LiteralPath $paks -File -Filter '*.pak')
$tweaks = @($files | Where-Object Name -match 'UnderTheTweaksAndFixes|UTTAF' | Where-Object Name -notmatch 'Wagon_Return|Sierra')
$sierra = @($files | Where-Object Name -match 'UnderTheSand_Sierra')
$variant = 'Stock'
if ($tweaks.Count) {
    if ($tweaks.Count -ne 1 -or $tweaks[0].Name -notmatch '_v2\.0\.0-beta1(4|5(\.1)?)_') { throw 'Expected one UTTAF Beta 14, 15 or 15.1. Check installed mods.' }
    $variant = 'UTTAFBeta14or15'
} elseif ($sierra.Count) {
    if ($sierra.Count -ne 1 -or $sierra[0].Name -notmatch '_v1\.0\.4_') { throw 'Only Sierra 1.0.4 is supported without UTTAF.' }
    $variant = 'Sierra104'
}
$returnFile = "UnderTheSand_Wagon_Return_${variant}_27_P.pak"
$hashes = @{@RETURNS@}
$hashes[$filename] = $hash
$install = @($filename, $returnFile)
$id = [guid]::NewGuid().ToString('N')
$backup = Join-Path $content "ModHubBackups\$id"
$stage = Join-Path $content "ModHubStage-$id"
$lock = [IO.FileStream]::new((Join-Path $paks '.modhub.lock'), [IO.FileMode]::CreateNew,[IO.FileAccess]::ReadWrite,[IO.FileShare]::None,4096,[IO.FileOptions]::DeleteOnClose)
$moved = @()
$added = @()
try {
    [IO.Directory]::CreateDirectory($stage) | Out-Null
    foreach ($name in $install) {
        $temp = Join-Path $stage $name
        [IO.File]::Copy((Join-Path $PSScriptRoot $name),$temp)
        if ((Get-UtsDigest $temp) -ne $hashes[$name]) { throw 'Copy verification failed.' }
    }
    foreach ($file in Get-ChildItem -LiteralPath $paks -File -Filter '*.pak') {
        if ($file.Name -eq $filename -or $file.Name -match $pattern) {
            [IO.Directory]::CreateDirectory($backup) | Out-Null
            [IO.File]::Move($file.FullName,(Join-Path $backup $file.Name))
            $moved += $file.Name
        }
    }
    foreach ($name in $install) {
        [IO.File]::Move((Join-Path $stage $name),(Join-Path $paks $name))
        $added += $name
    }
} catch {
    foreach ($name in $added) { [IO.File]::Delete((Join-Path $paks $name)) }
    foreach ($name in $moved) { [IO.File]::Move((Join-Path $backup $name),(Join-Path $paks $name)) }
    throw
} finally {
    if (Test-Path -LiteralPath $stage) { foreach ($name in $install) { [IO.File]::Delete((Join-Path $stage $name)) }
        [IO.Directory]::Delete($stage) }
    $lock.Dispose()
}
Write-Host "Installed $filename"
if ($moved) { Write-Host "Previous files backed up in $backup" }
Write-Host "Installed $returnFile"



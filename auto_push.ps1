$path = Get-Location
Write-Host "Avto-Push ishga tushdi. Fayllarni kuzatyapman..." -ForegroundColor Cyan

$watcher = New-Object System.IO.FileSystemWatcher
$watcher.Path = $path
$watcher.IncludeSubdirectories = $true
$watcher.EnableRaisingEvents = $true

$lastPush = [DateTime]::MinValue

$action = {
    $fullPath = $Event.SourceEventArgs.FullPath
    if ($fullPath -match "\\(\.git|venv|__pycache__|staticfiles)\\" -or $fullPath -like "*db.sqlite3*") {
        return
    }
    $now = Get-Date
    if (($now - $script:lastPush).TotalSeconds -lt 4) {
        return
    }
    $script:lastPush = $now
    Start-Sleep -Seconds 2

    git add .
    $status = git status --porcelain
    if ($status) {
        $msg = "Auto update: $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"
        git commit -m "$msg" | Out-Null
        git push origin main
        Write-Host "[$msg] GitHub'ga avtomatik yuklandi!" -ForegroundColor Green
    }
}

Register-ObjectEvent $watcher Changed -Action $action | Out-Null
Register-ObjectEvent $watcher Created -Action $action | Out-Null
Register-ObjectEvent $watcher Renamed -Action $action | Out-Null

while ($true) { Start-Sleep -Seconds 1 }

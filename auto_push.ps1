Write-Host "Avto-Push faol! VS Code'da saqlasangiz, o'zi GitHub'ga yuboradi..." -ForegroundColor Green

while ($true) {
    Start-Sleep -Seconds 3
    git add . 2>$null
    $changes = git status --porcelain
    if ($changes) {
        $time = Get-Date -Format "HH:mm:ss"
        git commit -m "Auto update at $time" 2>$null | Out-Null
        git push origin main 2>$null
        Write-Host "[$time] GitHub'ga yangilandi!" -ForegroundColor Cyan
    }
}

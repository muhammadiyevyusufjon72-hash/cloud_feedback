Write-Host "Avto-Push ishlayapti (xatolar ham ko'rsatiladi)..." -ForegroundColor Green

while ($true) {
    Start-Sleep -Seconds 3
    git add .
    $changes = git status --porcelain
    if ($changes) {
        $time = Get-Date -Format "HH:mm:ss"
        Write-Host "[$time] O'zgarish aniqlandi, GitHub'ga yuborilmoqda..." -ForegroundColor Yellow
        git commit -m "Auto update at $time"
        git push origin main
    }
}

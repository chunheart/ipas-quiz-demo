@echo off
echo 啟動 IPAS 刷題系統（示範版）...

REM === 切到本 .bat 所在的專案根目錄 ===
cd /d %~dp0

REM === 啟動 API Server（5001）===
start "IPAS API" cmd /k python ipas_exam\api.py

timeout /t 2 > nul

REM === 啟動 Web Server（5000）===
start "IPAS Web" cmd /k python ipas_exam\web.py

echo.
echo ✅ API (5001) 與 Web (5000) 已啟動
echo 📍 Web：http://127.0.0.1:5000
pause

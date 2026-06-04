@echo off
echo Abrindo Chrome com depuracao remota na porta 9222...
start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\chrome_debug"
echo.
echo Chrome iniciado! Acesse http://localhost:5000 nele.
echo Depois execute: python bot.py sua_planilha.xlsx
pause

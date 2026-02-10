@echo off
echo Запуск Beautiful OS в режиме разработки...
echo.
echo Загрузка Node.js окружения...
cd /d "%~dp0"
call npm run dev
pause

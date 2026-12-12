@echo off
chcp 65001 >nul
cd /d "%~dp0..\.."
echo 正在启动 Lean 判题服务...
start "" /b cmd /c "timeout /t 2 >nul & start http://localhost:8000/"
python scripts\lean_server.py 8000

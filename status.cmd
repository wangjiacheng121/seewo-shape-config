@echo off
chcp 65001 >nul
title 默认开启形状识别 - 状态
where py >nul 2>&1
if %errorlevel%==0 (
    py -3 "%~dp0shape_config.py" status
) else (
    python "%~dp0shape_config.py" status
)
echo.
pause

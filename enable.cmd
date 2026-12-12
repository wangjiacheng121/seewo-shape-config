@echo off
chcp 65001 >nul
title 默认开启形状识别 - 开启
echo ============================================
echo  默认开启「形状识别笔」配置工具 - 开启
echo ============================================
echo.
echo 建议先关闭希沃白板5 / 轻白板再操作，避免程序退出时覆盖配置。
echo.

where py >nul 2>&1
if %errorlevel%==0 (
    py -3 "%~dp0shape_config.py" apply
    goto :done
)
where python >nul 2>&1
if %errorlevel%==0 (
    python "%~dp0shape_config.py" apply
    goto :done
)
echo [失败] 未找到 Python，请先安装 Python 3 并加入 PATH。

:done
echo.
pause

@echo off
chcp 65001 >nul
title 默认开启形状识别 - 恢复默认
echo ============================================
echo  默认开启「形状识别笔」配置工具 - 恢复默认
echo ============================================
echo.
echo 会移除 DefaultPenMode 记录，恢复软件默认的关闭状态。
echo 建议先关闭希沃白板5 / 轻白板再操作。
echo.

where py >nul 2>&1
if %errorlevel%==0 (
    py -3 "%~dp0shape_config.py" revert
    goto :done
)
where python >nul 2>&1
if %errorlevel%==0 (
    python "%~dp0shape_config.py" revert
    goto :done
)
echo [失败] 未找到 Python，请先安装 Python 3 并加入 PATH。

:done
echo.
pause

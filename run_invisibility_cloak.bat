@echo off
title Harry Potter Invisibility Cloak
color 0A

echo.
echo ================================================
echo    🌟 HARRY POTTER INVISIBILITY CLOAK 🌟
echo ================================================
echo.
echo Choose your preferred version:
echo.
echo 1. GUI Version (Recommended) - Full controls
echo 2. Simple Version - Command line interface
echo 3. Advanced Version - Full features
echo 4. Test Installation
echo 5. Exit
echo.
echo ================================================
echo.

:menu
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto gui
if "%choice%"=="2" goto simple
if "%choice%"=="3" goto advanced
if "%choice%"=="4" goto test
if "%choice%"=="5" goto exit

echo Invalid choice. Please enter 1-5.
goto menu

:gui
echo.
echo Starting GUI Version...
echo.
python invisibility_cloak_gui.py
goto end

:simple
echo.
echo Starting Simple Version...
echo.
python simple_cloak.py
goto end

:advanced
echo.
echo Starting Advanced Version...
echo.
python invisibility_cloak.py
goto end

:test
echo.
echo Testing Installation...
echo.
python test_installation.py
echo.
pause
goto menu

:exit
echo.
echo Thanks for using the Invisibility Cloak!
echo.
pause
exit

:end
echo.
echo Application finished.
echo.
pause
goto menu


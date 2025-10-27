@echo off
REM Batch script to stop the Rust HTTP Client Docker container

echo ======================================
echo Stopping Rust HTTP Client Container
echo ======================================
echo.

SET CONTAINER_NAME=rust_http_client

REM Check if container is running
docker ps --format "{{.Names}}" | findstr /x "%CONTAINER_NAME%" >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo Container is not running.
    echo.
    
    REM Check if container exists but is stopped
    docker ps -a --format "{{.Names}}" | findstr /x "%CONTAINER_NAME%" >nul 2>&1
    if %ERRORLEVEL% EQU 0 (
        echo Container exists but is already stopped.
    ) else (
        echo Container does not exist.
    )
    echo.
    pause
    exit /b 0
)

echo Stopping container...
docker stop %CONTAINER_NAME%

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo Container stopped successfully!
    echo ========================================
    echo.
    echo To start the container again, run: start-container.bat
    echo To remove the container, run: docker rm %CONTAINER_NAME%
) else (
    echo.
    echo Failed to stop container!
    exit /b 1
)

echo.
pause

@echo off
REM Batch script to start the Rust HTTP Client Docker container
REM All services run in a single container managed by supervisord

echo ======================================
echo Starting Rust HTTP Client Container
echo ======================================
echo.

SET CONTAINER_NAME=py_rust_http
SET IMAGE_NAME=py_rust_http

REM Check if container is already running
docker ps -q -f name=%CONTAINER_NAME% 2>nul | findstr . >nul
if %ERRORLEVEL% EQU 0 (
    echo Container is already running!
    echo.
    echo Access URLs:
    echo   * Nginx:      http://localhost:8000
    echo   * Grafana:    http://localhost:3000 ^(admin/admin^)
    echo   * Prometheus: http://localhost:9091
    echo   * Metrics:    http://localhost:9090/metrics
    echo.
    pause
    exit /b 0
)

REM Check if container exists but is stopped
docker ps -aq -f name=%CONTAINER_NAME% 2>nul | findstr . >nul
if %ERRORLEVEL% EQU 0 (
    echo Found stopped container. Starting it...
    docker start %CONTAINER_NAME%
    if %ERRORLEVEL% NEQ 0 (
        echo Failed to start container!
        pause
        exit /b 1
    )
    goto :success
)

REM Build and run new container
echo Building Docker image...
docker build -f docker/Dockerfile -t %IMAGE_NAME% .

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo Starting container...
docker run -d --name %CONTAINER_NAME% -p 8080:8080 -p 8001:8001 -p 3000:3000 -p 9090:9090 %IMAGE_NAME%

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Failed to start container!
    pause
    exit /b 1
)

:success
echo.
echo ========================================
echo Container started successfully!
echo ========================================
echo.
echo Access URLs:
echo   * Backend:    http://localhost:8080
echo   * Metrics:    http://localhost:8001/metrics
echo   * Grafana:    http://localhost:3000 ^(admin/admin^)
echo   * Prometheus: http://localhost:9090
echo.
echo Waiting for services to start...
timeout /t 5 /nobreak > nul

echo.
echo Checking container status...
docker ps -f name=%CONTAINER_NAME%
echo.

echo Container is running! You can check logs with:
echo   docker logs -f %CONTAINER_NAME%
echo.
pause

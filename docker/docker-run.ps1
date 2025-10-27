# Docker run script for Rust HTTP Client with monitoring stack
# All services run in a single container managed by supervisord

param(
    [Parameter(Mandatory=$false)]
    [ValidateSet("start", "stop", "restart", "logs", "status", "shell")]
    [string]$Action = "start"
)

$ContainerName = "rust_http_client"
$ImageName = "rust_http_client"

function Start-Container {
    Write-Host "Building Docker image..." -ForegroundColor Cyan
    docker build -t $ImageName .
    
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Build failed!" -ForegroundColor Red
        exit 1
    }
    
    Write-Host "Starting container..." -ForegroundColor Cyan
    docker run -d `
        --name $ContainerName `
        -p 8000:8000 `
        -p 3000:3000 `
        -p 9090:9090 `
        -p 9091:9091 `
        $ImageName
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "`n========================================" -ForegroundColor Green
        Write-Host "Container started successfully!" -ForegroundColor Green
        Write-Host "========================================`n" -ForegroundColor Green
        Write-Host "Access URLs:" -ForegroundColor Yellow
        Write-Host "  • Nginx:      http://localhost:8000" -ForegroundColor White
        Write-Host "  • Grafana:    http://localhost:3000 (admin/admin)" -ForegroundColor White
        Write-Host "  • Prometheus: http://localhost:9091" -ForegroundColor White
        Write-Host "  • Metrics:    http://localhost:9090/metrics`n" -ForegroundColor White
        
        Write-Host "Waiting for services to start..." -ForegroundColor Cyan
        Start-Sleep -Seconds 5
        
        Write-Host "`nChecking service health..." -ForegroundColor Cyan
        Test-Services
    } else {
        Write-Host "Failed to start container!" -ForegroundColor Red
    }
}

function Stop-Container {
    Write-Host "Stopping container..." -ForegroundColor Cyan
    docker stop $ContainerName
    docker rm $ContainerName
    Write-Host "Container stopped and removed" -ForegroundColor Green
}

function Restart-Container {
    Stop-Container
    Start-Container
}

function Show-Logs {
    Write-Host "Showing container logs (Ctrl+C to exit)..." -ForegroundColor Cyan
    docker logs -f $ContainerName
}

function Show-Status {
    Write-Host "Container status:" -ForegroundColor Cyan
    docker ps -f name=$ContainerName
    
    Write-Host "`nService health check:" -ForegroundColor Cyan
    Test-Services
}

function Open-Shell {
    Write-Host "Opening shell in container..." -ForegroundColor Cyan
    docker exec -it $ContainerName /bin/bash
}

function Test-Services {
    $services = @(
        @{Name="Nginx"; URL="http://localhost:8000/health"},
        @{Name="Grafana"; URL="http://localhost:3000"},
        @{Name="Prometheus"; URL="http://localhost:9091"},
        @{Name="Metrics"; URL="http://localhost:9090/metrics"}
    )
    
    foreach ($service in $services) {
        try {
            $response = Invoke-WebRequest -Uri $service.URL -UseBasicParsing -TimeoutSec 2 -ErrorAction Stop
            if ($response.StatusCode -eq 200) {
                Write-Host "  ✓ $($service.Name) is UP" -ForegroundColor Green
            } else {
                Write-Host "  ✗ $($service.Name) returned status $($response.StatusCode)" -ForegroundColor Yellow
            }
        } catch {
            Write-Host "  ✗ $($service.Name) is DOWN" -ForegroundColor Red
        }
    }
}

# Main script
switch ($Action) {
    "start" { Start-Container }
    "stop" { Stop-Container }
    "restart" { Restart-Container }
    "logs" { Show-Logs }
    "status" { Show-Status }
    "shell" { Open-Shell }
}

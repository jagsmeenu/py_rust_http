#!/bin/bash
# Docker run script for Rust HTTP Client with monitoring stack
# All services run in a single container managed by supervisord

CONTAINER_NAME="rust_http_client"
IMAGE_NAME="rust_http_client"

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
WHITE='\033[1;37m'
NC='\033[0m' # No Color

start_container() {
    echo -e "${CYAN}Building Docker image...${NC}"
    docker build -t $IMAGE_NAME .
    
    if [ $? -ne 0 ]; then
        echo -e "${RED}Build failed!${NC}"
        exit 1
    fi
    
    echo -e "${CYAN}Starting container...${NC}"
    docker run -d \
        --name $CONTAINER_NAME \
        -p 8000:8000 \
        -p 3000:3000 \
        -p 9090:9090 \
        -p 9091:9091 \
        $IMAGE_NAME
    
    if [ $? -eq 0 ]; then
        echo -e "\n${GREEN}========================================"
        echo -e "Container started successfully!"
        echo -e "========================================${NC}\n"
        echo -e "${YELLOW}Access URLs:${NC}"
        echo -e "${WHITE}  • Nginx:      http://localhost:8000${NC}"
        echo -e "${WHITE}  • Grafana:    http://localhost:3000 (admin/admin)${NC}"
        echo -e "${WHITE}  • Prometheus: http://localhost:9091${NC}"
        echo -e "${WHITE}  • Metrics:    http://localhost:9090/metrics${NC}\n"
        
        echo -e "${CYAN}Waiting for services to start...${NC}"
        sleep 5
        
        echo -e "\n${CYAN}Checking service health...${NC}"
        test_services
    else
        echo -e "${RED}Failed to start container!${NC}"
    fi
}

stop_container() {
    echo -e "${CYAN}Stopping container...${NC}"
    docker stop $CONTAINER_NAME
    docker rm $CONTAINER_NAME
    echo -e "${GREEN}Container stopped and removed${NC}"
}

restart_container() {
    stop_container
    start_container
}

show_logs() {
    echo -e "${CYAN}Showing container logs (Ctrl+C to exit)...${NC}"
    docker logs -f $CONTAINER_NAME
}

show_status() {
    echo -e "${CYAN}Container status:${NC}"
    docker ps -f name=$CONTAINER_NAME
    
    echo -e "\n${CYAN}Service health check:${NC}"
    test_services
}

open_shell() {
    echo -e "${CYAN}Opening shell in container...${NC}"
    docker exec -it $CONTAINER_NAME /bin/bash
}

test_services() {
    local services=(
        "Nginx:http://localhost:8000/health"
        "Grafana:http://localhost:3000"
        "Prometheus:http://localhost:9091"
        "Metrics:http://localhost:9090/metrics"
    )
    
    for service in "${services[@]}"; do
        IFS=':' read -r name url <<< "$service"
        if curl -s -f -o /dev/null --max-time 2 "$url"; then
            echo -e "  ${GREEN}✓ $name is UP${NC}"
        else
            echo -e "  ${RED}✗ $name is DOWN${NC}"
        fi
    done
}

# Main script
case "${1:-start}" in
    start)
        start_container
        ;;
    stop)
        stop_container
        ;;
    restart)
        restart_container
        ;;
    logs)
        show_logs
        ;;
    status)
        show_status
        ;;
    shell)
        open_shell
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|logs|status|shell}"
        exit 1
        ;;
esac

#!/bin/bash
set -e

echo "========================================"
echo "Starting HTTP Client Monitoring Stack"
echo "========================================"

# Ensure log directories exist and have proper permissions
echo "Setting up directories and permissions..."
mkdir -p /var/log/nginx /var/log/supervisor /var/log/grafana /run/nginx /var/lib/prometheus /var/lib/grafana
chown -R www-data:www-data /var/log/nginx /run/nginx
chmod -R 755 /var/log/nginx
chown -R nobody:nogroup /var/lib/prometheus
chown -R nobody:nogroup /var/lib/grafana /var/log/grafana

# Test Nginx configuration
echo "Testing Nginx configuration..."
if nginx -t; then
    echo "✓ Nginx configuration is valid"
else
    echo "✗ Nginx configuration test failed"
    exit 1
fi

# Test Prometheus configuration
echo "Testing Prometheus configuration..."
if promtool check config /etc/prometheus/prometheus.yml; then
    echo "✓ Prometheus configuration is valid"
else
    echo "✗ Prometheus configuration test failed"
    exit 1
fi

echo ""
echo "========================================"
echo "All configurations validated successfully"
echo "========================================"
echo ""
echo "Services starting:"
echo "  ✓ Nginx          - Port 8000 (proxying to backend)"
echo "  ✓ Backend        - Port 8080 (internal)"
echo "  ✓ Metrics Server - Port 9090"
echo "  ✓ Prometheus     - Port 9091"
echo "  ✓ Grafana        - Port 3000"
echo ""
echo "Access URLs:"
echo "  • Nginx:      http://localhost:8000"
echo "  • Grafana:    http://localhost:3000 (admin/admin)"
echo "  • Prometheus: http://localhost:9091"
echo "  • Metrics:    http://localhost:9090/metrics"
echo ""
echo "========================================"
echo ""

# Start supervisor which will manage all services
exec /usr/bin/supervisord -c /etc/supervisor/conf.d/supervisord.conf

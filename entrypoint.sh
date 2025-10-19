#!/bin/bash
set -e

echo "Starting services..."

# Ensure log directories exist and have proper permissions
mkdir -p /var/log/nginx /var/log/supervisor /run/nginx
chown -R www-data:www-data /var/log/nginx
chmod -R 755 /var/log/nginx

# Test Nginx configuration
nginx -t

echo "Nginx configuration is valid"
echo "Starting Supervisor to manage services..."

# Start supervisor which will manage nginx and backend
exec /usr/bin/supervisord -c /etc/supervisor/conf.d/supervisord.conf

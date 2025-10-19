# Stage 1: Build Rust library
FROM rust:1.75-slim as rust_builder

RUN apt-get update && apt-get install -y \
    python3-dev \
    python3-pip \
    pkg-config \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

RUN pip3 install --no-cache-dir maturin

WORKDIR /build

COPY Cargo.toml ./
COPY src ./src

RUN maturin build --release

# Stage 2: Download and prepare Prometheus and Grafana
FROM alpine:latest as downloader

RUN apk add --no-cache wget tar

WORKDIR /tmp

# Download Prometheus
RUN wget https://github.com/prometheus/prometheus/releases/download/v2.45.0/prometheus-2.45.0.linux-amd64.tar.gz && \
    tar -xzf prometheus-2.45.0.linux-amd64.tar.gz && \
    mv prometheus-2.45.0.linux-amd64 prometheus

# Download Grafana
RUN wget https://dl.grafana.com/oss/release/grafana-10.2.2.linux-amd64.tar.gz && \
    tar -xzf grafana-10.2.2.linux-amd64.tar.gz && \
    mv grafana-10.2.2 grafana

# Stage 3: Final runtime image with everything
FROM python:3.11-slim

# Install Nginx, supervisor, and runtime dependencies
RUN apt-get update && apt-get install -y \
    nginx \
    supervisor \
    libssl3 \
    curl \
    fontconfig \
    && rm -rf /var/lib/apt/lists/*

# Copy built Rust wheel from builder
COPY --from=rust_builder /build/target/wheels/*.whl /tmp/

# Install the Rust library
RUN pip install --no-cache-dir /tmp/*.whl && rm /tmp/*.whl

# Copy Prometheus
COPY --from=downloader /tmp/prometheus/prometheus /usr/local/bin/
COPY --from=downloader /tmp/prometheus/promtool /usr/local/bin/

# Copy Grafana
COPY --from=downloader /tmp/grafana /usr/share/grafana

# Create necessary directories
RUN mkdir -p /etc/prometheus /var/lib/prometheus /var/log/prometheus \
    /etc/grafana/provisioning/datasources /etc/grafana/provisioning/dashboards \
    /var/lib/grafana /var/log/grafana \
    /var/log/supervisor /var/log/nginx /run/nginx /app

# Copy application files
WORKDIR /app
COPY client.py ./
COPY metrics_server.py ./
COPY nginx.conf /etc/nginx/nginx.conf
COPY prometheus.yml /etc/prometheus/prometheus.yml
COPY supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY entrypoint.sh /entrypoint.sh
COPY grafana-datasource.yml /etc/grafana/provisioning/datasources/datasource.yml
COPY grafana-dashboard.json /etc/grafana/provisioning/dashboards/dashboard.json

# Create Grafana dashboard provisioning config
RUN echo 'apiVersion: 1\n\
providers:\n\
  - name: "Default"\n\
    orgId: 1\n\
    folder: ""\n\
    type: file\n\
    disableDeletion: false\n\
    updateIntervalSeconds: 10\n\
    options:\n\
      path: /etc/grafana/provisioning/dashboards' > /etc/grafana/provisioning/dashboards/dashboard.yml

# Create Grafana config
RUN echo '[paths]\n\
data = /var/lib/grafana\n\
logs = /var/log/grafana\n\
plugins = /var/lib/grafana/plugins\n\
provisioning = /etc/grafana/provisioning\n\
\n\
[server]\n\
http_port = 3000\n\
domain = localhost\n\
\n\
[security]\n\
admin_user = admin\n\
admin_password = admin\n\
\n\
[auth.anonymous]\n\
enabled = true\n\
org_role = Viewer\n\
\n\
[users]\n\
allow_sign_up = false' > /etc/grafana/grafana.ini

RUN chmod +x /entrypoint.sh

# Set proper permissions
RUN chown -R nobody:nogroup /var/lib/prometheus /var/log/prometheus \
    /var/lib/grafana /var/log/grafana

# Expose ports
# 80: Nginx
# 3000: Grafana
# 9090: Metrics endpoint
# 9091: Prometheus
EXPOSE 80 3000 9090 9091

# Use supervisor to manage multiple processes
CMD ["/entrypoint.sh"]

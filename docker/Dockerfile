# Stage 1: Build Rust library
FROM python:3.10-slim AS rust_builder

# Install Rust and build dependencies
RUN apt-get update && apt-get install -y \
    curl \
    build-essential \
    pkg-config \
    libssl-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Rust
RUN curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
ENV PATH="/root/.cargo/bin:${PATH}"

RUN pip3 install --no-cache-dir maturin

WORKDIR /build

COPY Cargo.toml ./
COPY src ./src

RUN maturin build --release

# Stage 2: Final runtime image with all monitoring tools
FROM python:3.10-slim AS runtime

# Install dependencies
RUN apt-get update && apt-get install -y \
    nginx \
    supervisor \
    libssl3 \
    curl \
    wget \
    && rm -rf /var/lib/apt/lists/*

# Install Prometheus
RUN wget -q https://github.com/prometheus/prometheus/releases/download/v2.48.0/prometheus-2.48.0.linux-amd64.tar.gz && \
    tar -xzf prometheus-2.48.0.linux-amd64.tar.gz && \
    cp prometheus-2.48.0.linux-amd64/prometheus /usr/local/bin/ && \
    cp prometheus-2.48.0.linux-amd64/promtool /usr/local/bin/ && \
    rm -rf prometheus-2.48.0.linux-amd64*

# Install Grafana
RUN wget -q https://dl.grafana.com/oss/release/grafana-10.2.2.linux-amd64.tar.gz && \
    tar -xzf grafana-10.2.2.linux-amd64.tar.gz && \
    mv grafana-v10.2.2 /usr/share/grafana && \
    rm grafana-10.2.2.linux-amd64.tar.gz

# Copy built Rust wheel from builder
COPY --from=rust_builder /build/target/wheels/*.whl /tmp/

# Install Python dependencies
RUN pip install --no-cache-dir --break-system-packages flask prometheus_client && \
    pip install --no-cache-dir --break-system-packages /tmp/*.whl && \
    rm /tmp/*.whl

# Create necessary directories
RUN mkdir -p /etc/prometheus /var/lib/prometheus \
    /etc/grafana/provisioning/datasources \
    /etc/grafana/provisioning/dashboards \
    /var/lib/grafana /var/log/grafana \
    /var/log/supervisor /var/log/nginx /run/nginx \
    /app

# Copy application files
WORKDIR /app
COPY python/ ./python/
COPY config/nginx.conf /etc/nginx/nginx.conf
COPY docker/supervisord.conf /etc/supervisor/conf.d/supervisord.conf
COPY docker/entrypoint.sh /entrypoint.sh
COPY config/prometheus.yml /etc/prometheus/prometheus.yml
COPY config/grafana-datasource.yml /etc/grafana/provisioning/datasources/datasource.yml
COPY config/grafana-dashboards.yml /etc/grafana/provisioning/dashboards/dashboards.yml
COPY config/grafana-dashboard.json /etc/grafana/provisioning/dashboards/http-client.json

# Ensure traffic generator is executable
RUN chmod +x /app/python/internal_traffic_generator.py

# Configure Grafana
RUN echo "[server]" > /etc/grafana/grafana.ini && \
    echo "http_port = 3000" >> /etc/grafana/grafana.ini && \
    echo "http_addr = 0.0.0.0" >> /etc/grafana/grafana.ini && \
    echo "[security]" >> /etc/grafana/grafana.ini && \
    echo "admin_user = admin" >> /etc/grafana/grafana.ini && \
    echo "admin_password = admin" >> /etc/grafana/grafana.ini && \
    echo "[auth.anonymous]" >> /etc/grafana/grafana.ini && \
    echo "enabled = true" >> /etc/grafana/grafana.ini && \
    echo "org_role = Viewer" >> /etc/grafana/grafana.ini

# Set permissions
RUN chmod +x /entrypoint.sh && \
    chown -R nobody:nogroup /var/lib/prometheus && \
    chown -R nobody:nogroup /var/lib/grafana && \
    chown -R nobody:nogroup /var/log/grafana

# Expose ports
EXPOSE 8000 3000 9091 9090

# Use supervisor to manage multiple processes
CMD ["/entrypoint.sh"]

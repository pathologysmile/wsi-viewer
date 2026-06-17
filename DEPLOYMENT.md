# 部署指南 - WSI Browser

本文档提供 WSI Browser 的完整部署说明，包括本地开发、Docker 部署和生产环境配置。

---

## 📋 目录

- [系统要求](#系统要求)
- [快速开始](#快速开始)
- [本地部署](#本地部署)
- [Docker 部署](#docker-部署)
- [生产环境部署](#生产环境部署)
- [NIfTI 支持配置](#nifti-支持配置)
- [性能优化](#性能优化)
- [监控与维护](#监控与维护)
- [故障排除](#故障排除)

---

## 系统要求

### 硬件要求

| 组件 | 最低配置 | 推荐配置 |
|------|---------|---------|
| CPU | 2 核心 | 4+ 核心 |
| 内存 | 4 GB | 8+ GB |
| 存储 | 10 GB | 50+ GB (取决于幻灯片数量) |
| 网络 | 100 Mbps | 1 Gbps |

### 软件要求

**必需:**
- Python 3.10+ (推荐 3.13)
- Docker 20.10+ (可选，用于容器化部署)
- Redis 6.0+ (可选，用于缓存)

**可选:**
- NVIDIA GPU (用于加速 VTK.js 渲染)
- NFS/GlusterFS (用于分布式文件存储)

---

## 快速开始

### 方法 1: Docker Compose (推荐)

```bash
# 克隆仓库
git clone https://github.com/KatherLab/wsi-browser.git
cd wsi-browser

# 配置卷挂载 (编辑 docker-compose.yml)
# 将 /path/to/your/slides 替换为实际路径

# 启动服务
docker-compose up -d

# 访问应用
# http://localhost:8010
```

### 方法 2: 本地运行

```bash
# 安装依赖
pip install uv
uv sync

# 配置 config.yml
cp config.example.yml config.yml
# 编辑 config.yml 设置幻灯片路径

# 启动服务器
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010

# 访问应用
# http://localhost:8010
```

---

## 本地部署

### 1. 环境准备

#### Windows

```powershell
# 安装 Python 3.13
# 从 https://www.python.org/downloads/ 下载

# 安装 uv
pip install uv

# 克隆项目
git clone https://github.com/KatherLab/wsi-browser.git
cd wsi-viewer

# 安装依赖
uv sync

# 安装 OpenSlide (Windows)
# 从 https://openslide.org/download/ 下载 Windows 二进制文件
# 解压到 C:\openslide
# 添加到 PATH: $env:PATH += ";C:\openslide\bin"
```

#### Linux (Ubuntu/Debian)

```bash
# 安装系统依赖
sudo apt-get update
sudo apt-get install -y \
    python3.13 \
    python3.13-venv \
    openslide-tools \
    libopenslide0 \
    redis-server

# 安装 uv
pip install uv

# 克隆项目
git clone https://github.com/KatherLab/wsi-browser.git
cd wsi-browser

# 安装 Python 依赖
uv sync

# 启动 Redis
sudo systemctl start redis
sudo systemctl enable redis
```

#### macOS

```bash
# 使用 Homebrew 安装依赖
brew install python@3.13 openslide redis

# 安装 uv
pip install uv

# 克隆项目
git clone https://github.com/KatherLab/wsi-browser.git
cd wsi-browser

# 安装依赖
uv sync

# 启动 Redis
brew services start redis
```

### 2. 配置文件

创建 `config.yml`:

```yaml
# 幻灯片根目录
roots:
  - path: "D:/wsi-viewer/data"
    label: "My Slides"
  - path: "/path/to/nifti/files"
    label: "Medical Images"

# 文件扩展名
extensions:
  # WSI 格式
  - ".svs"
  - ".tif"
  - ".tiff"
  - ".ndpi"
  - ".scn"
  - ".mrxs"
  - ".bif"
  # NIfTI 格式
  - ".nii"
  - ".nii.gz"

# 排除的文件/文件夹
exclude:
  - "__pycache__"
  - "*.tmp"
  - ".git"

# 缓存配置
cache:
  enabled: true
  redis_url: "redis://localhost:6379/0"
  ttl_seconds:
    tree: 60        # 目录树缓存 (秒)
    thumb: 86400    # 缩略图缓存 (24小时)
    tile: 3600      # 瓦片缓存 (1小时)

# 缩略图生成
thumbnails:
  max_px: 512
  prefer_associated: true

# CORS 设置
cors_allow_origins: ["*"]  # 生产环境中应限制
```

### 3. 启动服务

```bash
# 开发模式 (自动重载)
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload

# 生产模式 (多 worker)
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --workers 4
```

### 4. 验证安装

```bash
# 检查健康状态
curl http://localhost:8010/health

# 预期响应:
# {"status":"ok","redis":"connected"}
```

---

## Docker 部署

### 1. Docker Compose 配置

`docker-compose.yml`:

```yaml
version: '3.8'

services:
  app:
    build: .
    ports:
      - "8010:8010"
    volumes:
      # 挂载幻灯片目录 (只读)
      - /path/to/your/slides:/data/slides:ro
      - /path/to/nifti/files:/data/nifti:ro
      # 挂载配置文件
      - ./config.yml:/app/config.yml:ro
    environment:
      - REDIS_URL=redis://redis:6379/0
      - WORKERS=4
    depends_on:
      redis:
        condition: service_healthy
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8010/health"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 10s

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    command: >
      redis-server
      --maxmemory 2gb
      --maxmemory-policy allkeys-lru
      --appendonly yes
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 10s
      timeout: 5s
      retries: 3

volumes:
  redis_data:
```

### 2. Dockerfile

`Dockerfile`:

```dockerfile
FROM python:3.13-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    libopenslide0 \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 创建工作目录
WORKDIR /app

# 复制依赖文件
COPY pyproject.toml uv.lock ./

# 安装 uv
RUN pip install uv

# 安装 Python 依赖
RUN uv sync --frozen

# 复制应用代码
COPY . .

# 创建非 root 用户
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app
USER appuser

# 暴露端口
EXPOSE 8010

# 健康检查
HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
    CMD curl -f http://localhost:8010/health || exit 1

# 启动命令
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8010", "--workers", "4"]
```

### 3. 构建和运行

```bash
# 构建镜像
docker-compose build

# 启动服务
docker-compose up -d

# 查看日志
docker-compose logs -f app

# 检查服务状态
docker-compose ps

# 停止服务
docker-compose down

# 完全清理 (包括数据卷)
docker-compose down -v
```

### 4. 更新部署

```bash
# 拉取最新代码
git pull

# 重新构建
docker-compose build --no-cache

# 重启服务
docker-compose up -d

# 清理旧镜像
docker image prune -f
```

---

## 生产环境部署

### 1. Nginx 反向代理

`/etc/nginx/sites-available/wsi-browser.conf`:

```nginx
upstream wsi_browser {
    server 127.0.0.1:8010;
}

server {
    listen 80;
    server_name wsi.example.com;
    
    # 重定向到 HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name wsi.example.com;
    
    # SSL 证书
    ssl_certificate /etc/ssl/certs/wsi.example.com.crt;
    ssl_certificate_key /etc/ssl/private/wsi.example.com.key;
    
    # SSL 配置
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;
    
    # 安全头
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    
    # 最大上传大小
    client_max_body_size 100M;
    
    # 静态文件缓存
    location /static/ {
        alias /app/app/static/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    # 代理到后端
    location / {
        proxy_pass http://wsi_browser;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket 支持
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        
        # 超时设置
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
    
    # 日志
    access_log /var/log/nginx/wsi-browser.access.log;
    error_log /var/log/nginx/wsi-browser.error.log;
}
```

启用配置:

```bash
sudo ln -s /etc/nginx/sites-available/wsi-browser.conf /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 2. Systemd 服务

`/etc/systemd/system/wsi-browser.service`:

```ini
[Unit]
Description=WSI Browser Application
After=network.target redis.service

[Service]
Type=simple
User=appuser
Group=appuser
WorkingDirectory=/opt/wsi-browser
Environment="PATH=/opt/wsi-browser/.venv/bin"
ExecStart=/opt/wsi-browser/.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8010 --workers 4
Restart=on-failure
RestartSec=5s

# 资源限制
LimitNOFILE=65536
MemoryMax=4G

# 安全设置
NoNewPrivileges=true
ProtectSystem=strict
ReadWritePaths=/opt/wsi-browser/data

[Install]
WantedBy=multi-user.target
```

启动服务:

```bash
sudo systemctl daemon-reload
sudo systemctl enable wsi-browser
sudo systemctl start wsi-browser
sudo systemctl status wsi-browser
```

### 3. 环境变量配置

创建 `.env` 文件:

```bash
# 应用配置
APP_HOST=0.0.0.0
APP_PORT=8010
WORKERS=4
LOG_LEVEL=info

# Redis 配置
REDIS_URL=redis://localhost:6379/0
REDIS_MAX_MEMORY=2gb

# 安全配置
SECRET_KEY=your-secret-key-here
CORS_ORIGINS=https://wsi.example.com

# 文件路径
SLIDE_ROOT=/data/slides
NIFTI_ROOT=/data/nifti
CONFIG_FILE=/app/config.yml
```

### 4. 备份策略

```bash
#!/bin/bash
# backup.sh - 自动备份脚本

BACKUP_DIR="/backup/wsi-browser"
DATE=$(date +%Y%m%d_%H%M%S)

# 创建备份目录
mkdir -p $BACKUP_DIR

# 备份配置文件
tar czf $BACKUP_DIR/config_$DATE.tar.gz \
    /opt/wsi-browser/config.yml \
    /opt/wsi-browser/.env

# 备份 Redis 数据
docker exec wsi-browser_redis_1 redis-cli BGSAVE
sleep 5
cp /var/lib/docker/volumes/wsi-browser_redis_data/_data/dump.rdb \
   $BACKUP_DIR/redis_$DATE.rdb

# 保留最近 7 天的备份
find $BACKUP_DIR -type f -mtime +7 -delete

echo "Backup completed: $DATE"
```

设置 cron 任务:

```bash
# 每天凌晨 2 点备份
0 2 * * * /opt/wsi-browser/backup.sh >> /var/log/wsi-backup.log 2>&1
```

---

## NIfTI 支持配置

### 1. 启用 NIfTI 文件支持

在 `config.yml` 中添加 NIfTI 扩展名:

```yaml
extensions:
  - ".nii"
  - ".nii.gz"
```

### 2. 测试 NIfTI 查看器

```bash
# 运行测试脚本
uv run python test_vtk_viewer.py

# 或使用一键测试
.\test_vtk_quick.ps1  # Windows
```

### 3. 性能优化

对于大型 NIfTI 文件 (>100MB):

```yaml
# config.yml
cache:
  ttl_seconds:
    nifti_meta: 3600  # NIfTI 元数据缓存 1 小时
```

### 4. 可选: 安装 nibabel

获取更详细的 NIfTI 元数据:

```bash
uv pip install nibabel
```

---

## 性能优化

### 1. Redis 优化

`redis.conf`:

```conf
# 内存限制
maxmemory 2gb
maxmemory-policy allkeys-lru

# 持久化
save 900 1
save 300 10
save 60 10000

# AOF
appendonly yes
appendfsync everysec

# 网络优化
tcp-keepalive 300
timeout 300
```

### 2. NFS 挂载优化

`/etc/fstab`:

```
nas.example.com:/slides /data/slides nfs \
    nfsvers=3,rsize=262144,wsize=262144,hard,noatime,nodiratime 0 0
```

### 3. 应用优化

```python
# 增加 worker 数量 (根据 CPU 核心数)
# workers = CPU_cores * 2 + 1

# 调整线程池
import multiprocessing
workers = multiprocessing.cpu_count() * 2 + 1
```

### 4. 浏览器缓存

在 Nginx 中启用:

```nginx
location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg)$ {
    expires 30d;
    add_header Cache-Control "public, immutable";
}
```

---

## 监控与维护

### 1. 健康检查

```bash
# 检查应用状态
curl http://localhost:8010/health

# 检查 Redis
docker exec wsi-browser_redis_1 redis-cli ping

# 检查磁盘空间
df -h /data/slides

# 检查内存使用
free -h
```

### 2. 日志管理

```bash
# 查看应用日志
docker-compose logs -f app

# 查看 Redis 日志
docker-compose logs -f redis

# 日志轮转 (logrotate)
# /etc/logrotate.d/wsi-browser
/var/log/wsi-browser/*.log {
    daily
    rotate 7
    compress
    delaycompress
    missingok
    notifempty
    create 0640 appuser appuser
}
```

### 3. 性能监控

安装 Prometheus + Grafana:

```yaml
# docker-compose.monitoring.yml
version: '3.8'

services:
  prometheus:
    image: prom/prometheus
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml

  grafana:
    image: grafana/grafana
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
```

### 4. 定期维护任务

```bash
#!/bin/bash
# maintenance.sh

# 清理 Docker 资源
docker system prune -f

# 清理 Redis
docker exec wsi-browser_redis_1 redis-cli FLUSHDB

# 重建索引
curl http://localhost:8010/api/reindex

# 检查更新
git fetch origin
git status

echo "Maintenance completed"
```

---

## 故障排除

### 问题 1: 幻灯片不显示

**症状:** 文件树为空或幻灯片未列出

**解决方案:**
```bash
# 1. 检查文件权限
ls -la /data/slides

# 2. 验证配置文件
cat config.yml

# 3. 检查文件扩展名
find /data/slides -name "*.svs" -o -name "*.nii"

# 4. 查看应用日志
docker-compose logs app | grep -i error

# 5. 重建索引
curl http://localhost:8010/api/reindex
```

### 问题 2: Redis 连接失败

**症状:** `/health` 端点返回 `redis: disconnected`

**解决方案:**
```bash
# 1. 检查 Redis 状态
docker-compose ps redis

# 2. 测试连接
docker exec wsi-browser_redis_1 redis-cli ping

# 3. 检查网络
docker network ls
docker inspect wsi-browser_default

# 4. 重启 Redis
docker-compose restart redis

# 5. 检查内存
docker stats wsi-browser_redis_1
```

### 问题 3: NIfTI 查看器加载失败

**症状:** 点击 .nii 文件后页面卡在加载中

**解决方案:**
```bash
# 1. 检查浏览器控制台 (F12)
# 查看是否有 JavaScript 错误

# 2. 验证文件路径
curl "http://localhost:8010/api/nifti/meta?path=/path/to/file.nii"

# 3. 检查文件大小
ls -lh /data/nifti/*.nii

# 4. 测试 API 端点
curl -I "http://localhost:8010/api/nifti/file?path=/path/to/file.nii"

# 5. 运行诊断脚本
uv run python test_vtk_viewer.py
```

### 问题 4: 性能缓慢

**症状:** 页面加载慢，瓦片渲染延迟

**解决方案:**
```bash
# 1. 检查 CPU/内存使用
top
htop

# 2. 检查 Redis 命中率
docker exec wsi-browser_redis_1 redis-cli INFO stats | grep hit

# 3. 增加 worker 数量
# 编辑 docker-compose.yml: WORKERS=8

# 4. 优化 NFS 挂载
mount | grep slides
# 确保使用了 noatime,nodiratime

# 5. 检查网络带宽
iftop
```

### 问题 5: 内存溢出

**症状:** 应用崩溃，OOM Killer 触发

**解决方案:**
```bash
# 1. 限制 Redis 内存
# docker-compose.yml:
# command: redis-server --maxmemory 2gb

# 2. 限制应用内存
# systemd service:
# MemoryMax=4G

# 3. 调整缓存 TTL
# config.yml:
# cache:
#   ttl_seconds:
#     tile: 1800  # 减少到 30 分钟

# 4. 监控内存使用
docker stats
```

---

## 安全建议

### 1. 访问控制

```nginx
# Nginx 基本认证
location / {
    auth_basic "WSI Browser";
    auth_basic_user_file /etc/nginx/.htpasswd;
    proxy_pass http://wsi_browser;
}
```

创建密码文件:

```bash
sudo apt-get install apache2-utils
sudo htpasswd -c /etc/nginx/.htpasswd admin
```

### 2. SSL/TLS 配置

使用 Let's Encrypt:

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d wsi.example.com
```

### 3. 防火墙配置

```bash
# UFW (Ubuntu)
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable

# firewalld (CentOS)
sudo firewall-cmd --permanent --add-service=http
sudo firewall-cmd --permanent --add-service=https
sudo firewall-cmd --reload
```

### 4. 文件权限

```bash
# 设置正确的权限
sudo chown -R appuser:appuser /opt/wsi-browser
sudo chmod -R 755 /opt/wsi-browser
sudo chmod 600 /opt/wsi-browser/.env
```

---

## 升级指南

### 从 v1.x 升级到 v2.x

```bash
# 1. 备份当前配置
cp config.yml config.yml.backup
cp docker-compose.yml docker-compose.yml.backup

# 2. 拉取最新代码
git pull origin main

# 3. 检查配置变更
diff config.yml config.yml.backup

# 4. 重新构建
docker-compose build --no-cache

# 5. 迁移数据 (如果需要)
# 参考 MIGRATION.md

# 6. 重启服务
docker-compose up -d

# 7. 验证功能
curl http://localhost:8010/health
```

---

## 附录

### A. 常用命令速查

```bash
# Docker
docker-compose up -d              # 启动服务
docker-compose down               # 停止服务
docker-compose logs -f            # 查看日志
docker-compose restart            # 重启服务
docker-compose build              # 重新构建

# 应用
uv run uvicorn app.main:app       # 启动服务器
uv run pytest                     # 运行测试
uv run ruff check app/            # 代码检查

# 系统
systemctl status wsi-browser      # 检查服务状态
journalctl -u wsi-browser -f      # 查看系统日志
```

### B. 配置文件示例

完整的 `config.yml` 示例见 `config.example.yml`

### C. 相关文档

- [README.md](README.md) - 项目概述
- [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md) - NIfTI 集成指南
- [VTK_VIEWER_README.md](VTK_VIEWER_README.md) - VTK.js 查看器文档
- [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) - 实现总结

---

**最后更新:** 2026-05-01  
**版本:** v2.0.0

如有问题，请提交 [GitHub Issue](https://github.com/KatherLab/wsi-browser/issues)

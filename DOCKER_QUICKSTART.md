# Docker 快速部署指南

5 分钟内部署 WSI Browser，支持 WSI 和 NIfTI 文件查看。

---

## 🚀 快速开始（5 分钟）

### 步骤 1: 克隆仓库

```bash
git clone https://github.com/KatherLab/wsi-browser.git
cd wsi-browser
```

### 步骤 2: 准备幻灯片目录

```bash
# 创建示例目录结构
mkdir -p data/slides
mkdir -p data/nifti

# 复制你的文件
cp /path/to/your/*.svs data/slides/
cp /path/to/your/*.nii data/nifti/
```

### 步骤 3: 配置 docker-compose.yml

编辑 `docker-compose.yml`，修改卷挂载路径：

```yaml
volumes:
  # 修改为你的实际路径
  - ./data/slides:/data/slides:ro
  - ./data/nifti:/data/nifti:ro
```

### 步骤 4: 创建配置文件

创建 `config.yml`:

```yaml
roots:
  - path: "/data/slides"
    label: "WSI Slides"
  - path: "/data/nifti"
    label: "Medical Images"

extensions:
  - ".svs"
  - ".tif"
  - ".tiff"
  - ".ndpi"
  - ".scn"
  - ".mrxs"
  - ".bif"
  - ".nii"
  - ".nii.gz"

exclude:
  - "__pycache__"
  - "*.tmp"

cache:
  enabled: true
  redis_url: "redis://redis:6379/0"
  ttl_seconds:
    tree: 60
    thumb: 86400
    tile: 3600

thumbnails:
  max_px: 512
  prefer_associated: true

cors_allow_origins: ["*"]
```

### 步骤 5: 启动服务

```bash
# 一键启动
docker-compose up -d

# 查看日志
docker-compose logs -f
```

等待看到：
```
app_1   | INFO:     Application startup complete.
```

### 步骤 6: 访问应用

打开浏览器：**http://localhost:8010**

🎉 **完成！** 你现在可以浏览和查看医学影像文件了。

---

## 📦 完整 Docker Compose 配置

`docker-compose.yml`:

```yaml
version: '3.8'

services:
  app:
    build: .
    container_name: wsi-browser
    ports:
      - "8010:8010"
    volumes:
      # 幻灯片目录（只读）
      - ./data/slides:/data/slides:ro
      - ./data/nifti:/data/nifti:ro
      # 配置文件
      - ./config.yml:/app/config.yml:ro
    environment:
      - REDIS_URL=redis://redis:6379/0
      - WORKERS=4
      - LOG_LEVEL=info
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
    networks:
      - wsi-network

  redis:
    image: redis:7-alpine
    container_name: wsi-redis
    ports:
      - "127.0.0.1:6379:6379"  # 仅本地访问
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
    networks:
      - wsi-network

volumes:
  redis_data:
    driver: local

networks:
  wsi-network:
    driver: bridge
```

---

## 🔧 常用操作

### 查看服务状态

```bash
# 检查容器状态
docker-compose ps

# 预期输出:
# NAME           STATUS                    PORTS
# wsi-browser    Up 2 minutes (healthy)    0.0.0.0:8010->8010/tcp
# wsi-redis      Up 2 minutes (healthy)    127.0.0.1:6379->6379/tcp
```

### 查看日志

```bash
# 实时日志
docker-compose logs -f

# 仅应用日志
docker-compose logs -f app

# 仅 Redis 日志
docker-compose logs -f redis

# 最近 100 行
docker-compose logs --tail=100
```

### 重启服务

```bash
# 重启所有服务
docker-compose restart

# 仅重启应用
docker-compose restart app

# 完全重建
docker-compose down
docker-compose up -d --build
```

### 停止服务

```bash
# 停止但保留数据
docker-compose stop

# 停止并删除容器
docker-compose down

# 完全清理（包括数据卷）
docker-compose down -v
```

### 更新应用

```bash
# 1. 拉取最新代码
git pull

# 2. 重新构建
docker-compose build --no-cache

# 3. 重启服务
docker-compose up -d

# 4. 清理旧镜像
docker image prune -f
```

---

## 📊 监控和维护

### 健康检查

```bash
# 检查应用健康状态
curl http://localhost:8010/health

# 预期响应:
# {"status":"ok","redis":"connected"}
```

### 资源监控

```bash
# 实时资源使用
docker stats wsi-browser wsi-redis

# 预期输出:
# CONTAINER       CPU %   MEM USAGE / LIMIT   MEM %
# wsi-browser     2.5%    256MiB / 4GiB       6.25%
# wsi-redis       0.5%    128MiB / 2GiB       6.25%
```

### 缓存管理

```bash
# 查看 Redis 统计
docker exec wsi-redis redis-cli INFO stats

# 清除所有缓存
docker exec wsi-redis redis-cli FLUSHDB

# 查看缓存大小
docker exec wsi-redis redis-cli DBSIZE
```

### 备份数据

```bash
# 备份 Redis 数据
docker exec wsi-redis redis-cli BGSAVE
sleep 5
cp ~/.docker/volumes/wsi-browser_redis_data/_data/dump.rdb \
   ./backup/redis_$(date +%Y%m%d).rdb

# 备份配置
tar czf backup/config_$(date +%Y%m%d).tar.gz \
    config.yml docker-compose.yml
```

---

## 🐛 故障排除

### 问题 1: 容器无法启动

```bash
# 查看详细错误
docker-compose logs app

# 常见原因:
# 1. 端口被占用
sudo lsof -i :8010

# 2. 配置文件错误
cat config.yml

# 3. 卷挂载路径不存在
ls -la ./data/slides
```

**解决方案:**
```bash
# 修复后重新启动
docker-compose down
docker-compose up -d
```

### 问题 2: Redis 连接失败

```bash
# 检查 Redis 状态
docker-compose ps redis

# 测试连接
docker exec wsi-redis redis-cli ping

# 查看 Redis 日志
docker-compose logs redis
```

**解决方案:**
```bash
# 重启 Redis
docker-compose restart redis

# 检查网络
docker network inspect wsi-browser_wsi-network
```

### 问题 3: 幻灯片不显示

```bash
# 1. 验证文件存在
docker exec wsi-browser ls -la /data/slides

# 2. 检查文件权限
ls -la ./data/slides

# 3. 验证配置
docker exec wsi-browser cat /app/config.yml

# 4. 重建索引
curl http://localhost:8010/api/reindex
```

**解决方案:**
```bash
# 确保文件扩展名在配置中
# config.yml:
# extensions:
#   - ".svs"
#   - ".nii"
```

### 问题 4: 内存不足

```bash
# 检查内存使用
docker stats --no-stream

# 查看系统内存
free -h
```

**解决方案:**
```yaml
# docker-compose.yml - 限制 Redis 内存
redis:
  command: >
    redis-server
    --maxmemory 1gb
    --maxmemory-policy allkeys-lru

# 限制应用内存
app:
  deploy:
    resources:
      limits:
        memory: 2G
```

### 问题 5: NIfTI 查看器加载慢

```bash
# 1. 检查文件大小
ls -lh ./data/nifti/*.nii

# 2. 测试 API 响应时间
curl -w "@curl-format.txt" -o /dev/null -s \
  "http://localhost:8010/api/nifti/file?path=/data/nifti/file.nii"
```

**解决方案:**
- 使用较小的测试文件（< 50MB）
- 增加 Redis 缓存 TTL
- 启用浏览器缓存

---

## 🔒 安全加固

### 1. 限制 Redis 访问

```yaml
# docker-compose.yml
redis:
  ports:
    - "127.0.0.1:6379:6379"  # 仅本地访问
  command: >
    redis-server
    --requirepass your-strong-password
    --maxmemory 2gb
```

### 2. 启用 HTTPS

使用 Nginx 反向代理：

```yaml
# docker-compose.yml
services:
  nginx:
    image: nginx:alpine
    ports:
      - "443:443"
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./ssl:/etc/nginx/ssl:ro
    depends_on:
      - app
```

### 3. 添加基本认证

```nginx
# nginx.conf
location / {
    auth_basic "WSI Browser";
    auth_basic_user_file /etc/nginx/.htpasswd;
    proxy_pass http://app:8010;
}
```

创建密码文件：
```bash
docker run --rm httpd:alpine htpasswd -nb admin password > .htpasswd
```

---

## 📈 性能优化

### 1. 调整 Worker 数量

```yaml
# docker-compose.yml
app:
  environment:
    - WORKERS=8  # CPU核心数 * 2 + 1
```

### 2. 优化 Redis

```yaml
redis:
  command: >
    redis-server
    --maxmemory 4gb
    --maxmemory-policy allkeys-lru
    --tcp-keepalive 300
    --timeout 300
```

### 3. NFS 挂载优化

```yaml
# 如果使用 NFS
volumes:
  - type: volume
    source: slides
    target: /data/slides
    read_only: true
    volume:
      nocopy: true

volumes:
  slides:
    driver_opts:
      type: nfs
      o: nfsvers=3,rsize=262144,wsize=262144,hard,noatime,nodiratime
      device: ":/path/to/slides"
```

---

## 🔄 自动化部署

### Docker Swarm

```bash
# 初始化 Swarm
docker swarm init

# 部署栈
docker stack deploy -c docker-compose.yml wsi-browser

# 查看服务
docker service ls

# 扩展副本
docker service scale wsi-browser_app=3
```

### Kubernetes

`k8s/deployment.yaml`:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: wsi-browser
spec:
  replicas: 3
  selector:
    matchLabels:
      app: wsi-browser
  template:
    metadata:
      labels:
        app: wsi-browser
    spec:
      containers:
      - name: app
        image: wsi-browser:latest
        ports:
        - containerPort: 8010
        volumeMounts:
        - name: slides
          mountPath: /data/slides
          readOnly: true
      volumes:
      - name: slides
        persistentVolumeClaim:
          claimName: slides-pvc
```

---

## 📝 环境变量参考

| 变量 | 默认值 | 说明 |
|------|--------|------|
| `REDIS_URL` | `redis://redis:6379/0` | Redis 连接字符串 |
| `WORKERS` | `4` | Uvicorn worker 数量 |
| `LOG_LEVEL` | `info` | 日志级别 (debug/info/warning/error) |
| `CONFIG_FILE` | `/app/config.yml` | 配置文件路径 |
| `SLIDE_ROOT` | `/data/slides` | 幻灯片根目录 |
| `NIFTI_ROOT` | `/data/nifti` | NIfTI 文件根目录 |

---

## 🆘 获取帮助

### 文档

- [完整部署指南](DEPLOYMENT.md)
- [部署检查清单](DEPLOYMENT_CHECKLIST.md)
- [NIfTI 集成指南](NIFTI_INTEGRATION.md)
- [VTK.js 查看器文档](VTK_VIEWER_README.md)

### 社区支持

- **GitHub Issues:** https://github.com/KatherLab/wsi-browser/issues
- **Discussions:** https://github.com/KatherLab/wsi-browser/discussions

### 紧急联系

- 运维团队: ops@example.com
- 技术支持: support@example.com

---

**Docker 部署版本:** v1.0  
**最后更新:** 2026-05-01

🎊 **祝你部署顺利！**

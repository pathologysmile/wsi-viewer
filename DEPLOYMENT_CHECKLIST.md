# 部署检查清单

在部署 WSI Browser 之前，请使用此检查清单确保所有配置正确。

---

## 📋 部署前检查

### 系统环境

- [ ] Python 3.10+ 已安装
- [ ] Docker 20.10+ 已安装（如使用容器化部署）
- [ ] Redis 6.0+ 可用（可选）
- [ ] 至少 4GB 可用内存
- [ ] 至少 10GB 可用磁盘空间
- [ ] 防火墙端口已配置（8010, 6379）

### 文件准备

- [ ] 幻灯片文件已放置在指定目录
- [ ] NIfTI 文件已放置（如需要）
- [ ] `config.yml` 已创建并配置
- [ ] `.env` 文件已创建（生产环境）
- [ ] SSL 证书已准备（生产环境）

### 配置文件验证

- [ ] `roots` 路径正确且可访问
- [ ] `extensions` 包含所需格式
- [ ] `cache.redis_url` 正确配置
- [ ] `cors_allow_origins` 已限制（生产环境）
- [ ] 文件权限设置正确

---

## 🚀 Docker 部署检查

### Docker Compose

- [ ] `docker-compose.yml` 卷挂载路径正确
- [ ] Redis 内存限制已设置（maxmemory）
- [ ] 健康检查已配置
- [ ] 重启策略设置为 `unless-stopped`
- [ ] 环境变量已配置

### 构建和启动

```bash
# 1. 构建镜像
docker-compose build

# 2. 启动服务
docker-compose up -d

# 3. 验证容器运行
docker-compose ps

# 4. 检查日志
docker-compose logs -f app
```

- [ ] 所有容器状态为 `Up`
- [ ] 无错误日志
- [ ] 健康检查通过

### 网络和安全

- [ ] 端口映射正确（8010:8010）
- [ ] Redis 端口仅在内部网络暴露
- [ ] 幻灯片目录以只读方式挂载（`:ro`）
- [ ] 使用非 root 用户运行

---

## 🖥️ 本地部署检查

### 依赖安装

```bash
# 1. 安装 uv
pip install uv

# 2. 同步依赖
uv sync

# 3. 验证 OpenSlide
python -c "import openslide; print(openslide.__version__)"
```

- [ ] 所有 Python 依赖已安装
- [ ] OpenSlide 库可用
- [ ] Redis 客户端可连接

### 配置验证

```bash
# 1. 检查配置文件
cat config.yml

# 2. 测试路径访问
ls -la /path/to/slides

# 3. 验证扩展名
find /path/to/slides -name "*.svs" | head -5
```

- [ ] 配置文件语法正确
- [ ] 幻灯片路径可访问
- [ ] 文件扩展名匹配配置

### 启动服务

```bash
# 开发模式
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload

# 生产模式
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --workers 4
```

- [ ] 服务器成功启动
- [ ] 无启动错误
- [ ] Worker 数量正确

---

## 🧪 功能测试

### API 端点测试

```bash
# 1. 健康检查
curl http://localhost:8010/health

# 预期响应:
# {"status":"ok","redis":"connected"}
```

- [ ] `/health` 返回正常状态
- [ ] Redis 连接成功

```bash
# 2. 目录树
curl http://localhost:8010/api/tree

# 预期响应:
# [{"id":"...","name":"...","type":"dir"}]
```

- [ ] `/api/tree` 返回目录结构
- [ ] 根目录正确显示

```bash
# 3. 缩略图
curl -I http://localhost:8010/api/thumb/slide_id

# 预期响应:
# HTTP/1.1 200 OK
# Content-Type: image/jpeg
```

- [ ] 缩略图生成成功
- [ ] 响应头正确

### NIfTI 功能测试

```bash
# 1. 运行测试脚本
uv run python test_vtk_viewer.py
```

- [ ] VTK 查看器页面可访问
- [ ] NIfTI 文件元数据可读
- [ ] 文件下载端点工作正常

```bash
# 2. 浏览器测试
# 访问 http://localhost:8010
# 点击 .nii 文件
```

- [ ] VTK.js 查看器在新标签页打开
- [ ] 图像加载成功（3-5 秒内）
- [ ] 视图切换功能正常
- [ ] 窗宽窗位调整有效
- [ ] 缩放和平移流畅

### WSI 功能测试

```bash
# 浏览器测试
# 访问 http://localhost:8010
# 点击 .svs 文件
```

- [ ] OpenSeadragon 查看器加载
- [ ] 瓦片渲染正常
- [ ] 缩放和平移流畅
- [ ] 比例尺显示正确
- [ ] 元数据面板显示信息

---

## 🔒 安全检查

### 访问控制

- [ ] CORS 原点已限制（生产环境）
- [ ] 基本认证已启用（如需要）
- [ ] SSL/TLS 已配置（生产环境）
- [ ] 敏感文件权限正确（`.env`, `config.yml`）

### 网络安全

- [ ] 防火墙规则已配置
- [ ] 仅暴露必要端口
- [ ] Redis 未公开暴露
- [ ] 使用 HTTPS（生产环境）

### 文件安全

- [ ] 幻灯片目录只读挂载
- [ ] 应用以非 root 用户运行
- [ ] 临时文件定期清理
- [ ] 日志文件权限正确

---

## 📊 性能验证

### 基准测试

```bash
# 1. 并发请求测试
ab -n 100 -c 10 http://localhost:8010/health

# 2. 瓦片加载测试
# 在浏览器中打开幻灯片，快速缩放/平移
```

- [ ] 响应时间 < 100ms（健康检查）
- [ ] 瓦片加载时间 < 500ms
- [ ] 无内存泄漏迹象

### 资源监控

```bash
# 1. CPU 使用率
top -p $(pgrep uvicorn)

# 2. 内存使用
docker stats wsi-browser_app_1

# 3. 磁盘 I/O
iostat -x 1
```

- [ ] CPU 使用率合理（< 80%）
- [ ] 内存使用稳定
- [ ] 磁盘 I/O 无瓶颈

### 缓存效率

```bash
# Redis 命中率
docker exec wsi-browser_redis_1 redis-cli INFO stats | grep hit
```

- [ ] 缓存命中率 > 80%
- [ ] Redis 内存使用合理
- [ ] 键过期正常工作

---

## 🔄 高可用性检查

### 故障恢复

```bash
# 1. 重启应用容器
docker-compose restart app

# 2. 验证自动恢复
curl http://localhost:8010/health
```

- [ ] 应用自动重启
- [ ] 服务快速恢复
- [ ] 缓存重新建立

### 备份验证

```bash
# 1. 执行备份
./backup.sh

# 2. 验证备份文件
ls -lh /backup/wsi-browser/
```

- [ ] 备份成功完成
- [ ] 备份文件完整
- [ ] 旧备份自动清理

---

## 📝 文档检查

- [ ] README.md 已更新
- [ ] DEPLOYMENT.md 已阅读
- [ ] NIFTI_INTEGRATION.md 已了解
- [ ] 运维团队已培训
- [ ] 紧急联系人列表已准备

---

## ✅ 最终确认

### 部署前

- [ ] 所有测试通过
- [ ] 配置文件已审查
- [ ] 备份已完成
- [ ] 回滚计划已准备
- [ ] 监控已配置

### 部署后

- [ ] 服务正常运行
- [ ] 所有功能验证通过
- [ ] 监控系统正常
- [ ] 日志轮转配置
- [ ] 用户通知已发送

---

## 🆘 紧急回滚

如果部署失败，执行以下步骤：

```bash
# 1. 停止新服务
docker-compose down

# 2. 恢复旧版本
git checkout <previous-tag>
docker-compose build
docker-compose up -d

# 3. 恢复配置
cp config.yml.backup config.yml

# 4. 验证服务
curl http://localhost:8010/health

# 5. 通知团队
echo "Deployment rolled back" | mail -s "WSI Browser Rollback" team@example.com
```

---

## 📞 支持联系

- **GitHub Issues:** https://github.com/KatherLab/wsi-browser/issues
- **文档:** DEPLOYMENT.md, README.md
- **紧急联系:** ops-team@example.com

---

**检查清单版本:** v1.0  
**最后更新:** 2026-05-01

✅ **所有项目检查完成后，可以安全部署！**

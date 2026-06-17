# WSI Browser - 运行指南

## ✅ 服务状态

**服务器已成功启动！**

- **访问地址**: http://localhost:8010
- **健康检查**: http://localhost:8010/health
- **运行模式**: 开发模式（支持热重载）

---

## 📂 数据目录

当前配置的数据目录：`D:\wsi-viewer\data`

### 如何添加 WSI 文件

1. **将 WSI 文件复制到数据目录**：
   ```powershell
   # 复制你的 .svs, .tif, .ndpi 等文件到：
   D:\wsi-viewer\data
   ```

2. **支持的格式**：
   - `.svs` (Aperio)
   - `.tif`, `.tiff` (TIFF)
   - `.ndpi` (Hamamatsu)
   - `.scn` (Leica)
   - `.mrxs` (MIRAX)
   - `.bif` (Ventana)
   - `.czi` (Zeiss)
   - `.dcm` (DICOM)
   - 等等...

3. **刷新浏览器**即可看到新添加的切片

---

## 🎯 使用方式

### 1. 浏览切片
- 打开 http://localhost:8010
- 左侧显示目录树
- 点击目录展开查看切片
- 网格视图显示缩略图

### 2. 查看切片
- 点击任意切片卡片
- 进入全屏查看器
- 支持缩放、平移
- 右侧显示元数据

### 3. API 端点
```
GET /api/tree              # 获取目录树
GET /api/thumb/{slide_id}  # 获取缩略图
GET /api/meta/{slide_id}   # 获取元数据
GET /dzi/{slide_id}.dzi    # Deep Zoom 描述符
GET /health                # 健康检查
```

---

## ⚙️ 配置说明

配置文件：`config.yml`

### 修改数据路径
```yaml
roots:
  - path: "D:/your/custom/path"  # 修改为你的路径
    label: "My Slides"
```

### 启用 Redis 缓存（可选）
```yaml
cache:
  enabled: true
  redis_url: "redis://localhost:6379/0"
```

---

## 🛑 停止服务

在运行服务器的终端按 `Ctrl+C`

---

## 🐳 Docker 部署（生产环境）

如果需要容器化部署：

```powershell
# 1. 修改 docker-compose.yml 中的卷挂载路径
# 2. 构建并启动
docker-compose build
docker-compose up -d

# 3. 查看日志
docker-compose logs -f wsi-browser

# 4. 停止
docker-compose down
```

---

## 🔧 故障排除

### 问题：看不到切片文件
- 检查文件扩展名是否在 `config.yml` 的 `extensions` 列表中
- 确认文件路径正确
- 刷新浏览器

### 问题：端口被占用
修改启动命令的端口：
```powershell
uv run uvicorn app.main:app --host 0.0.0.0 --port 9000 --reload
```

### 问题：性能慢
- 启用 Redis 缓存
- 增加 worker 数量：`--workers 4`
- 使用 SSD 存储 WSI 文件

---

## 📊 性能优化建议

1. **多 Worker 模式**（移除 `--reload`）：
   ```powershell
   uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --workers 4
   ```

2. **启用 Redis**：
   - 安装 Redis
   - 修改 `config.yml` 启用缓存

3. **NFS 优化**（如果使用网络存储）：
   - 调整挂载参数
   - 增加超时时间

---

## 📝 更多信息

- 项目文档：`README.md`
- SDK 使用：`SDK_README.md`
- 配置示例：`config.example.yml`

---

**祝使用愉快！** 🎉

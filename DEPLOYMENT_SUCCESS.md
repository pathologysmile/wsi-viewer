# 🎉 WSI Browser 部署成功！

## ✅ 当前状态

**服务器正在运行中！**

- **访问地址**: http://localhost:8010
- **运行模式**: 开发模式（支持代码热重载）
- **数据目录**: `D:\wsi-viewer\data`
- **配置文件**: `D:\wsi-viewer\config.yml`

---

## 📋 已完成的工作

1. ✅ 创建数据目录 `D:\wsi-viewer\data`
2. ✅ 更新配置文件指向正确的数据路径
3. ✅ 安装所有依赖包（40个包）
4. ✅ 启动 Uvicorn 服务器
5. ✅ 验证健康检查端点（返回 200 OK）
6. ✅ 创建运行指南和测试脚本

---

## 🚀 下一步操作

### 1️⃣ 访问 Web 界面

在浏览器中打开：**http://localhost:8010**

你会看到：
- 左侧：目录树导航
- 右侧：切片浏览区域（网格/列表视图）

### 2️⃣ 添加 WSI 文件

将你的全切片图像文件复制到：
```
D:\wsi-viewer\data
```

支持的格式：
- `.svs` (Aperio)
- `.tif`, `.tiff` (TIFF)
- `.ndpi` (Hamamatsu)
- `.scn` (Leica)
- `.mrxs` (MIRAX)
- `.bif` (Ventana)
- `.czi` (Zeiss)
- `.dcm` (DICOM)
- 以及其他 OpenSlide 支持的格式

### 3️⃣ 刷新浏览器

添加文件后，刷新浏览器即可看到新的切片！

---

## 🎯 使用指南

### 浏览切片
1. 点击左侧目录树展开文件夹
2. 右侧显示该目录下的所有切片
3. 可以切换网格视图或列表视图
4. 每个卡片显示缩略图和文件名

### 查看切片详情
1. 点击任意切片卡片
2. 进入全屏查看器
3. 使用鼠标滚轮缩放
4. 拖拽平移图像
5. 右侧面板显示元数据（尺寸、厂商、放大倍数等）

### 工具栏功能
- 🔍 放大/缩小
- 🏠 重置视图
- 📐 显示/隐藏比例尺
- 📊 显示/隐藏侧边栏
- ⛶ 全屏模式

---

## ⚙️ 配置选项

### 修改数据路径

编辑 `config.yml`：
```yaml
roots:
  - path: "D:/your/custom/path"  # 修改这里
    label: "My Slides"
```

然后重启服务器（Ctrl+C 停止，再运行启动命令）

### 添加多个数据源

```yaml
roots:
  - path: "D:/slides/research"
    label: "Research"
  - path: "D:/slides/clinical"
    label: "Clinical"
```

### 启用 Redis 缓存（可选）

1. 安装并启动 Redis
2. 修改 `config.yml`：
```yaml
cache:
  enabled: true
  redis_url: "redis://localhost:6379/0"
```

---

## 🛑 停止服务

在运行服务器的终端窗口按 **Ctrl+C**

---

## 🔄 重新启动服务

```powershell
cd D:\wsi-viewer
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

---

## 🐳 Docker 部署（生产环境）

如果需要更稳定的生产部署：

### 1. 修改 docker-compose.yml

编辑第 36 行，将挂载路径改为你的实际路径：
```yaml
volumes:
  - D:/wsi-viewer/data:/data/slides:ro
```

同时修改 `config.yml`：
```yaml
roots:
  - path: "/data/slides"
    label: "My Slides"
```

### 2. 构建并启动

```powershell
docker-compose build
docker-compose up -d
```

### 3. 查看日志

```powershell
docker-compose logs -f wsi-browser
```

### 4. 停止服务

```powershell
docker-compose down
```

---

## 🔧 常见问题

### Q: 看不到添加的切片文件？
**A**: 
- 确认文件扩展名在 `config.yml` 的 `extensions` 列表中
- 刷新浏览器（Ctrl+F5 强制刷新）
- 检查文件是否在配置的根目录下

### Q: 端口 8010 被占用？
**A**: 修改启动命令的端口：
```powershell
uv run uvicorn app.main:app --host 0.0.0.0 --port 9000 --reload
```

### Q: 缩略图加载很慢？
**A**:
- 首次生成需要时间，后续会从缓存读取
- 启用 Redis 缓存可提升性能
- 考虑增加 worker 数量

### Q: 如何查看服务器日志？
**A**: 服务器日志会显示在运行 uvicorn 的终端窗口中

### Q: 支持多大的文件？
**A**: 
- 理论上无限制（取决于内存和磁盘）
- 建议单个文件不超过 10GB
- 千兆像素图像完全支持

---

## 📊 性能优化建议

### 开发环境
当前配置已足够，无需额外优化

### 生产环境
1. **多 Worker 模式**：
   ```powershell
   uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --workers 4
   ```

2. **启用 Redis 缓存**：显著提升重复访问速度

3. **使用 SSD**：WSI 文件通常很大，SSD 可加快读取

4. **NFS 优化**（如果使用网络存储）：
   - 挂载参数：`nfsvers=3,rsize=262144,wsize=262144,hard,noatime`

---

## 📝 相关文档

- **完整文档**: `README.md`
- **SDK 使用**: `SDK_README.md`, `SDK_USAGE.md`
- **运行指南**: `RUNNING_GUIDE.md`
- **配置示例**: `config.example.yml`
- **测试脚本**: `test_running.py`

---

## 🎓 学习资源

项目实现了以下关键技术：
- FastAPI 异步 Web 框架
- OpenSlide WSI 图像处理
- OpenSeadragon 深度缩放查看器
- Redis 分布式缓存
- Vue.js 3 前端框架
- Deep Zoom 瓦片技术

查看源代码了解实现细节！

---

## ✨ 特色功能

- 🔬 **高性能查看**: 流畅的千兆像素图像缩放和平移
- 📏 **智能比例尺**: 基于元数据的自动 µm/mm 测量
- 🗂️ **文件浏览器**: 层级目录导航，支持搜索和过滤
- 🖼️ **缩略图**: 快速预览，视口感知的懒加载
- 📊 **元数据显示**: 查看切片属性、扫描仪信息、分辨率等
- 🚀 **Redis 缓存**: 跨工作进程共享缓存
- 💾 **降级缓存**: Redis 不可用时使用本地 LRU 缓存
- 🔒 **安全防护**: 路径遍历保护，防止越权访问

---

## 🆘 获取帮助

遇到问题？

1. 查看服务器日志（终端输出）
2. 检查 `README.md` 的故障排除部分
3. 查看 GitHub Issues: https://github.com/KatherLab/wsi-browser/issues

---

**现在就开始探索你的病理切片吧！** 🔬✨

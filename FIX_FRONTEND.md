# WSI Viewer 前端问题 - 快速修复方案

## 🎯 问题总结

根据你的描述"前端一直在加载但是打不开网页"，结合服务器日志分析，最可能的原因是：

### **CDN资源加载失败** （90%的可能性）

页面依赖两个外部CDN资源：
1. Vue.js (from unpkg.com)
2. OpenSeadragon (from cdn.jsdelivr.net)

如果这些资源被防火墙、代理或网络策略阻止，页面将无法正常工作。

---

## ✅ 推荐解决方案（3步完成）

### 第1步：下载本地JS文件

运行以下命令下载必要的JavaScript库到本地：

```powershell
cd D:\wsi-viewer

# 创建目录
New-Item -ItemType Directory -Force -Path "app\static\js"

# 下载 Vue.js
Invoke-WebRequest -Uri "https://unpkg.com/vue@3/dist/vue.global.prod.js" -OutFile "app\static\js\vue.global.prod.js"

# 下载 OpenSeadragon  
Invoke-WebRequest -Uri "https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js" -OutFile "app\static\js\openseadragon.min.js"
```

或者使用Python脚本（如果PowerShell下载失败）：
```powershell
python download_cdn_resources.py
```

### 第2步：修改HTML模板

编辑文件：`D:\wsi-viewer\app\templates\index.html`

找到第8-9行：
```html
<script src="https://unpkg.com/vue@3/dist/vue.global.prod.js"></script>
<script src="https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js"></script>
```

**替换为：**
```html
<script src="/static/js/vue.global.prod.js"></script>
<script src="/static/js/openseadragon.min.js"></script>
```

保存文件。

### 第3步：重启服务器

在运行服务器的终端中：
1. 按 `Ctrl+C` 停止当前服务器
2. 重新启动：

```powershell
cd D:\wsi-viewer
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

服务器会自动检测到文件变化并重新加载。

---

## 🔍 验证修复

1. **打开浏览器**访问：http://localhost:8010

2. **按F12打开开发者工具**，检查：
   - Console标签：应该没有红色错误
   - Network标签：所有请求应该是200状态

3. **测试功能**：
   - 应该能看到左侧的文件树
   - 应该能看到右侧的缩略图网格
   - 点击.svs文件应该能打开查看器

---

## 🛠️ 其他可能的问题

### 问题A：某些缩略图显示失败

从日志看到部分.svs文件无法识别或超时：
```
cannot identify image file 'TCGA-OR-A5J1-01Z-00-DX1...svs'
Operation timed out after 20s
```

**解决方案：**
这些文件可能已损坏或格式特殊。暂时不影响其他文件的使用。如需修复，可以：
1. 增加超时时间（编辑app/main.py第710行）
2. 移除损坏的文件

### 问题B：页面仍然无法加载

**检查清单：**
- [ ] 服务器是否正常运行？（查看终端输出）
- [ ] 浏览器地址是否正确？（http://localhost:8010）
- [ ] 是否清除了浏览器缓存？（Ctrl+F5硬刷新）
- [ ] JS文件是否成功下载？（检查app/static/js目录）
- [ ] HTML模板是否已修改？（确认使用本地路径）

**调试步骤：**
```powershell
# 1. 检查服务器状态
curl http://localhost:8010/health

# 2. 检查JS文件是否存在
ls app\static\js

# 3. 查看服务器日志
# 在运行服务器的终端中查看是否有错误
```

---

## 📝 技术说明

### 为什么CDN会失败？
- 公司/学校网络可能阻止外部CDN
- 防火墙或代理服务器拦截
- DNS解析问题
- CDN服务暂时不可用

### 使用本地资源的优势
- ✓ 不依赖外部网络
- ✓ 加载速度更快
- ✓ 更稳定可靠
- ✓ 适合内网部署

---

## 🆘 需要帮助？

如果按照上述步骤操作后仍有问题，请提供：

1. **浏览器Console截图**（按F12 -> Console标签）
2. **浏览器Network截图**（按F12 -> Network标签，刷新页面）
3. **服务器终端输出**
4. **执行结果：**
   ```powershell
   ls app\static\js
   ```

---

## 📚 相关文档

- [FRONTEND_TROUBLESHOOTING.md](FRONTEND_TROUBLESHOOTING.md) - 详细故障排查指南
- [README.md](README.md) - 完整项目文档
- [SERVER_STARTED.md](SERVER_STARTED.md) - 服务器启动信息

---

**建议立即执行"推荐解决方案"的3个步骤，这是最快最有效的修复方法！** 🚀

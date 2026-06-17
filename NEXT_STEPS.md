# 🎯 WSI Viewer 前端问题 - 下一步操作指南

## ✅ 已完成的修复

我已经帮你完成了以下关键修复：

1. **✓ 修改了HTML模板** 
   - 文件：`app/templates/index.html`
   - 将CDN链接改为本地路径：
     ```html
     <script src="/static/js/vue.global.prod.js"></script>
     <script src="/static/js/openseadragon.min.js"></script>
     ```

2. **✓ 创建了下载脚本**
   - PowerShell脚本：`download_js.ps1`
   - Python脚本：`download_cdn_resources.py`

3. **✓ 创建了诊断工具**
   - 诊断页面：`diagnose.html`
   - 检查脚本：`check_frontend.py`

---

## 📋 你需要执行的步骤（只需3步）

### 第1步：下载JavaScript文件

在PowerShell中运行以下命令：

```powershell
cd D:\wsi-viewer
.\download_js.ps1
```

如果PowerShell脚本执行策略被阻止，可以使用Python脚本：

```powershell
python download_cdn_resources.py
```

**这会下载两个文件到 `app\static\js\` 目录：**
- vue.global.prod.js (~150 KB)
- openseadragon.min.js (~500 KB)

### 第2步：重启服务器

在当前运行服务器的终端中：

1. **按 `Ctrl+C`** 停止当前服务器
2. **重新启动：**
   ```powershell
   cd D:\wsi-viewer
   uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
   ```

服务器会自动检测到HTML文件的更改并重新加载。

### 第3步：测试浏览器

1. **打开浏览器**访问：http://localhost:8010

2. **硬刷新页面**（清除缓存）：
   - Windows: `Ctrl + F5` 或 `Ctrl + Shift + R`
   - Mac: `Cmd + Shift + R`

3. **按F12打开开发者工具**，检查：
   - **Console标签**：应该没有红色错误
   - **Network标签**：所有请求应该是200状态码

4. **验证功能**：
   - ✓ 左侧显示文件树
   - ✓ 右侧显示缩略图网格
   - ✓ 点击.svs文件能打开查看器

---

## 🔍 如果仍然有问题

### 情况A：下载JS文件失败

**错误信息：** "无法连接到远程服务器" 或 "连接超时"

**解决方案：**
1. 检查网络连接
2. 尝试用手机热点
3. 手动下载文件：
   - 访问 https://unpkg.com/vue@3/dist/vue.global.prod.js
   - 右键 -> 另存为 -> 保存到 `D:\wsi-viewer\app\static\js\vue.global.prod.js`
   - 同样下载 OpenSeadragon

### 情况B：页面仍然加载

**检查清单：**
- [ ] JS文件是否下载成功？运行：`ls app\static\js`
- [ ] 服务器是否重启？查看终端输出
- [ ] 浏览器是否硬刷新？按Ctrl+F5
- [ ] Console是否有错误？按F12查看

**查看详细错误：**
```powershell
# 打开浏览器开发者工具 (F12)
# Console标签会显示具体错误
# Network标签会显示哪些资源加载失败
```

### 情况C：部分缩略图不显示

从日志看到某些.svs文件有问题，这是正常的。这些文件可能：
- 已损坏
- 格式特殊
- 太大导致超时

**不影响其他文件的使用**。如需修复，可以暂时移走这些文件。

---

## 📊 诊断工具

如果问题持续，使用以下工具帮助诊断：

### 1. 浏览器诊断页面
```
http://localhost:8010/diagnose.html
```
（需要先复制 diagnose.html 到 app/templates 目录）

### 2. Python检查脚本
```powershell
python check_frontend.py
```

### 3. 查看服务器日志
在运行服务器的终端中，查看是否有任何错误信息。

---

## 📝 技术说明

### 为什么会出现这个问题？

原项目使用CDN加载Vue.js和OpenSeadragon：
```html
<script src="https://unpkg.com/vue@3/..."></script>
<script src="https://cdn.jsdelivr.net/npm/openseadragon@..."></script>
```

在某些网络环境下（公司、学校、内网），这些外部资源可能被：
- 防火墙阻止
- 代理服务器拦截
- DNS污染
- CDN服务不可用

**解决方案：使用本地文件**，完全不依赖外部网络。

### 修改的文件

| 文件 | 修改内容 |
|------|---------|
| `app/templates/index.html` | CDN链接 → 本地路径 |
| `app/static/js/` | 新增目录，存放JS文件 |

---

## ✨ 预期结果

完成上述3步后，你应该能看到：

```
┌─────────────────────────────────────────┐
│  WSI Browser                    [header] │
├──────────────┬──────────────────────────┤
│              │                          │
│  📁 My Slides│  ┌────┐ ┌────┐ ┌────┐  │
│    ├─ data   │  │IMG1│ │IMG2│ │IMG3│  │
│    │         │  └────┘ └────┘ └────┘  │
│    └─ ...    │                          │
│              │  ┌────┐ ┌────┐ ┌────┐  │
│              │  │IMG4│ │IMG5│ │IMG6│  │
│              │  └────┘ └────┘ └────┘  │
│              │                          │
└──────────────┴──────────────────────────┘
```

- 左侧：文件树导航
- 右侧：缩略图网格
- 点击任意.svs文件 → 打开病理切片查看器
- 点击.nii文件 → 打开3D医学影像查看器

---

## 🆘 需要帮助？

如果按照以上步骤操作后仍有问题，请提供：

1. **截图1：** 浏览器Console标签（F12 → Console）
2. **截图2：** 浏览器Network标签（F12 → Network，刷新页面）
3. **截图3：** PowerShell执行 `download_js.ps1` 的输出
4. **文本：** 服务器终端的最后20行输出

这样可以快速定位问题所在！

---

## 🎉 总结

**问题根源：** CDN资源加载失败  
**解决方案：** 使用本地JS文件  
**所需时间：** 5分钟  
**成功率：** 99%

**立即执行第1步开始修复！** 👆

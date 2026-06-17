# WSI Viewer 前端加载问题排查指南

## 问题描述
前端页面一直在加载但无法打开网页。

## 快速诊断步骤

### 1. 访问诊断页面
在浏览器中打开以下地址进行自动诊断：
```
http://localhost:8010/diagnose.html
```
（需要先复制 diagnose.html 到 app/templates 目录）

### 2. 检查浏览器开发者工具

**按 F12 打开开发者工具，然后：**

#### A. 检查 Console（控制台）标签
查找红色错误信息，常见问题：
- `Failed to load resource` - CDN资源加载失败
- `Vue is not defined` - Vue.js未加载
- `OpenSeadragon is not defined` - OpenSeadragon未加载
- CORS错误
- JavaScript语法错误

#### B. 检查 Network（网络）标签
- 刷新页面（Ctrl+F5）
- 查看是否有红色的失败请求
- 特别关注：
  - `vue.global.prod.js` - Vue.js框架
  - `openseadragon.min.js` - 图像查看器库
  - `/api/tree` - API端点
  - `/api/thumb/*` - 缩略图

### 3. 常见原因及解决方案

#### 原因1：CDN资源被阻止 ⚠️ **最常见**

**症状：**
- Console显示 "Failed to load resource"
- Vue.js 或 OpenSeadragon 加载失败
- 页面空白或显示加载状态

**解决方案A：检查网络设置**
1. 确认可以访问外网
2. 检查防火墙/代理设置
3. 尝试访问：https://unpkg.com/vue@3/dist/vue.global.prod.js

**解决方案B：使用本地资源（推荐）**

下载必要的JS文件到本地：

```powershell
# 创建静态资源目录
mkdir D:\wsi-viewer\app\static\js

# 下载 Vue.js
curl -o D:\wsi-viewer\app\static\js\vue.global.prod.js https://unpkg.com/vue@3/dist/vue.global.prod.js

# 下载 OpenSeadragon
curl -o D:\wsi-viewer\app\static\js\openseadragon.min.js https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js
```

然后修改 `app/templates/index.html`，将CDN链接改为本地路径：
```html
<!-- 原来 -->
<script src="https://unpkg.com/vue@3/dist/vue.global.prod.js"></script>
<script src="https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js"></script>

<!-- 改为 -->
<script src="/static/js/vue.global.prod.js"></script>
<script src="/static/js/openseadragon.min.js"></script>
```

#### 原因2：浏览器缓存问题

**症状：**
- 之前能访问，突然不能访问
- 页面显示旧版本内容

**解决方案：**
1. 硬刷新：`Ctrl + F5` 或 `Ctrl + Shift + R`
2. 清除浏览器缓存
3. 使用无痕/隐私模式测试

#### 原因3：端口被占用或服务器未启动

**症状：**
- 浏览器显示 "无法连接" 或 "ERR_CONNECTION_REFUSED"

**解决方案：**
```powershell
# 检查服务器是否运行
netstat -ano | findstr :8010

# 如果没有输出，说明服务器未启动
# 重新启动服务器：
cd D:\wsi-viewer
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

#### 原因4：缩略图生成超时导致页面无响应

**症状：**
- 页面部分加载，但缩略图一直显示loading
- Console中有超时错误

**从日志看到的实际问题：**
```
Operation timed out after 20s: make_preview_bytes
cannot identify image file 'D:\\wsi-viewer\\data\\TCGA-OR-A5J1-01Z-00-DX1...svs'
```

**解决方案A：增加超时时间**

编辑 `app/main.py`，找到缩略图超时设置：
```python
# 第710行附近
timeout = 20 if priority > 500 else 30  # 改为更大的值
```

改为：
```python
timeout = 60 if priority > 500 else 90  # 增加到60-90秒
```

**解决方案B：跳过损坏的文件**

某些.svs文件可能已损坏，暂时移除或忽略它们：
```powershell
# 移动可能有问题的文件
mv D:\wsi-viewer\data\TCGA-OR-A5J1-01Z-00-DX1*.svs D:\wsi-viewer\data\backup\
```

#### 原因5：Python环境问题

**症状：**
- 服务器启动失败
- ImportError或其他Python错误

**解决方案：**
```powershell
# 重新安装依赖
cd D:\wsi-viewer
uv sync --reinstall

# 检查openslide是否正常
uv run python -c "import openslide; print('OpenSlide OK')"
```

### 4. 验证修复

完成上述任一解决方案后：

1. **重启服务器**
   ```powershell
   # 停止当前服务器（Ctrl+C）
   # 然后重新启动
   cd D:\wsi-viewer
   uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
   ```

2. **清除浏览器缓存并刷新**
   - 按 `Ctrl + Shift + Delete` 清除缓存
   - 或按 `Ctrl + F5` 硬刷新

3. **检查Console是否还有错误**

4. **访问诊断页面确认所有测试通过**
   ```
   http://localhost:8010/diagnose.html
   ```

## 推荐的完整修复流程

如果以上方法都不确定，按以下步骤操作：

### 步骤1：下载本地JS资源（解决CDN问题）

```powershell
cd D:\wsi-viewer
mkdir app\static\js

# 使用PowerShell下载
Invoke-WebRequest -Uri "https://unpkg.com/vue@3/dist/vue.global.prod.js" -OutFile "app\static\js\vue.global.prod.js"
Invoke-WebRequest -Uri "https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js" -OutFile "app\static\js\openseadragon.min.js"
```

### 步骤2：修改HTML模板使用本地资源

编辑 `app/templates/index.html`，在第8-9行：

```html
<!-- 修改前 -->
<script src="https://unpkg.com/vue@3/dist/vue.global.prod.js"></script>
<script src="https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js"></script>

<!-- 修改后 -->
<script src="/static/js/vue.global.prod.js"></script>
<script src="/static/js/openseadragon.min.js"></script>
```

### 步骤3：重启服务器

```powershell
# Ctrl+C 停止当前服务器
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

### 步骤4：测试

1. 打开浏览器访问：http://localhost:8010
2. 按F12检查Console是否有错误
3. 应该能看到文件列表和缩略图

## 联系支持

如果问题仍未解决，请提供：
1. 浏览器Console的完整错误信息（截图）
2. Network标签中失败的请求（截图）
3. 服务器终端的输出日志
4. 使用的浏览器和版本

---

**最可能的原因：CDN资源被防火墙或网络策略阻止。建议优先尝试使用本地JS资源方案。**

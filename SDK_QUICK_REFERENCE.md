# WSI Viewer SDK v2.0 - 快速参考

## 🚀 30 秒快速开始

```python
from wsi_sdk import WSIViewer

viewer = WSIViewer("./data")
viewer.launch()
# 访问 http://localhost:8010
```

---

## 📦 安装

```bash
pip install -e .
```

---

## 💡 常用示例

### 基础用法
```python
from wsi_sdk import WSIViewer
viewer = WSIViewer("./slides")
viewer.launch()
```

### 自定义端口
```python
from wsi_sdk import WSIViewer, ServerConfig
viewer = WSIViewer("./slides", server=ServerConfig(port=9000))
viewer.launch()
```

### 自动打开浏览器
```python
from wsi_sdk import WSIViewer
viewer = WSIViewer("./slides", auto_open=True)
viewer.launch()
```

### 启用缓存
```python
from wsi_sdk import WSIViewer, CacheConfig
cache = CacheConfig(enabled=True)
viewer = WSIViewer("./slides", cache=cache)
viewer.launch()
```

### 完整配置
```python
from wsi_sdk import WSIViewer, CacheConfig, ThumbnailConfig, ServerConfig

viewer = WSIViewer(
    data_dir="./slides",
    label="My Collection",
    cache=CacheConfig(enabled=True),
    thumbnails=ThumbnailConfig(max_px=1024),
    server=ServerConfig(port=9000, workers=4),
    auto_open=True
)
viewer.launch(wait=True)
```

### 使用工厂函数
```python
from wsi_sdk import create_viewer
viewer = create_viewer(
    "./slides",
    port=9000,
    enable_cache=True,
    auto_open=True
)
viewer.launch()
```

### 上下文管理器
```python
from wsi_sdk import WSIViewer
with WSIViewer("./slides") as viewer:
    print(f"Running at {viewer.url}")
    # 工作...
# 自动停止
```

---

## 🔧 配置对象

### CacheConfig
```python
CacheConfig(
    enabled=False,                    # 是否启用
    redis_url="redis://localhost:6379/0",  # Redis URL
    ttl_tree=60,                      # 目录树缓存（秒）
    ttl_thumb=86400,                  # 缩略图缓存（秒）
    ttl_tile=3600                     # 切片缓存（秒）
)
```

### ThumbnailConfig
```python
ThumbnailConfig(
    max_px=512,              # 最大尺寸（像素）
    prefer_associated=True   # 优先使用关联图像
)
```

### ServerConfig
```python
ServerConfig(
    host="0.0.0.0",          # 监听地址
    port=8010,               # 端口
    workers=1,               # 工作进程数
    reload=False,            # 自动重载
    log_level=LogLevel.INFO, # 日志级别
    cors_origins=["*"]       # CORS 源
)
```

---

## 🎯 API 方法

### WSIViewer 方法

| 方法 | 说明 | 示例 |
|------|------|------|
| `launch()` | 启动服务器 | `viewer.launch(wait=True)` |
| `stop()` | 停止服务器 | `viewer.stop()` |
| `open_browser()` | 打开浏览器 | `viewer.open_browser()` |
| `get_api_url()` | 获取 API URL | `viewer.get_api_url()` |

### WSIViewer 属性

| 属性 | 类型 | 说明 |
|------|------|------|
| `url` | str | 服务器 URL |
| `is_running` | bool | 运行状态 |
| `data_dir` | Path | 数据目录 |

---

## 💻 命令行

```bash
# 基本用法
wsi-viewer /path/to/slides

# 自定义端口
wsi-viewer /path/to/slides --port 9000

# 自动打开浏览器
wsi-viewer /path/to/slides --open-browser

# 启用缓存
wsi-viewer /path/to/slides --enable-cache

# 多 worker
wsi-viewer /path/to/slides --workers 4

# 完整示例
wsi-viewer ./slides --port 9000 --open-browser --enable-cache
```

---

## 🔗 支持的格式

- **WSI**: `.svs`, `.tif`, `.tiff`, `.ndpi`, `.scn`, `.mrxs`, `.bif`, `.czi`, `.dcm`
- **NIfTI**: `.nii`, `.nii.gz`

---

## 📚 更多资源

- [完整使用指南](SDK_USAGE_GUIDE.md)
- [封装总结报告](SDK_REFACTORING_SUMMARY.md)
- [测试脚本](test_new_sdk.py)

---

**版本**: 2.0.0  
**最后更新**: 2026-05-02

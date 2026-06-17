# WSI Viewer SDK v2.0 - 使用指南

## 📖 概述

WSI Viewer SDK 是一个现代化的 Python 库，用于快速部署基于 Web 的全切片医学影像（WSI）查看器。支持多种病理图像格式和 NIfTI 医学影像文件。

### ✨ 主要特性

- 🎯 **简单易用** - 3 行代码启动服务器
- 🖼️ **多格式支持** - SVS, TIFF, NDPI, MRXS, NIfTI 等
- 🔍 **Deep Zoom** - 高性能金字塔切片浏览
- 💾 **缓存优化** - 支持 Redis 分布式缓存
- 🌐 **RESTful API** - 完整的 API 文档
- 🔒 **CORS 支持** - 跨域访问友好
- 📱 **响应式设计** - 支持桌面和移动设备

---

## 🚀 快速开始

### 安装

```bash
pip install wsi-viewer-sdk
```

或从源码安装：

```bash
cd D:\wsi-viewer
pip install -e .
```

### 基础用法

```python
from wsi_sdk import WSIViewer

# 创建查看器
viewer = WSIViewer("/path/to/slides")

# 启动服务器
viewer.launch()

# 访问 http://localhost:8010 查看图像
```

### 高级用法

```python
from wsi_sdk import WSIViewer, CacheConfig, ThumbnailConfig

# 配置缓存
cache_cfg = CacheConfig(
    enabled=True,
    redis_url="redis://localhost:6379/0",
    ttl_thumb=86400  # 缩略图缓存 24 小时
)

# 配置缩略图
thumb_cfg = ThumbnailConfig(
    max_px=1024,  # 更高分辨率的缩略图
    prefer_associated=True
)

# 创建查看器
viewer = WSIViewer(
    data_dir="/path/to/slides",
    label="My Pathology Slides",
    cache=cache_cfg,
    thumbnails=thumb_cfg,
    auto_open=True  # 自动打开浏览器
)

# 启动并等待
viewer.launch(wait=True)
```

### 使用上下文管理器

```python
from wsi_sdk import WSIViewer

# 自动管理服务器生命周期
with WSIViewer("/path/to/slides", port=9000) as viewer:
    print(f"Server running at: {viewer.url}")
    print(f"API docs at: {viewer.get_api_url()}")
    
    # 在这里执行你的代码
    # ...
    
# 退出时自动停止服务器
print("Server stopped")
```

---

## 📚 API 参考

### WSIViewer 类

#### 构造函数

```python
WSIViewer(
    data_dir: Union[str, Path],      # WSI 文件目录（必需）
    label: str = "My Slides",        # 显示名称
    cache: Optional[CacheConfig] = None,      # 缓存配置
    thumbnails: Optional[ThumbnailConfig] = None,  # 缩略图配置
    server: Optional[ServerConfig] = None,      # 服务器配置
    extensions: Optional[List[str]] = None,     # 支持的文件扩展名
    exclude: Optional[List[str]] = None,        # 排除的模式
    auto_open: bool = False          # 自动打开浏览器
)
```

#### 方法

##### launch()

启动服务器

```python
viewer.launch(
    wait: bool = False,              # 是否阻塞等待
    open_browser: Optional[bool] = None  # 是否打开浏览器
)
```

##### stop()

停止服务器

```python
viewer.stop()
```

##### open_browser()

在默认浏览器中打开查看器

```python
viewer.open_browser()
```

#### 属性

- `is_running` (bool) - 服务器是否正在运行
- `url` (str) - 服务器 URL
- `data_dir` (Path) - 数据目录路径

---

### 配置类

#### CacheConfig

缓存配置

```python
CacheConfig(
    enabled: bool = False,                    # 是否启用缓存
    redis_url: str = "redis://localhost:6379/0",  # Redis URL
    ttl_tree: int = 60,                       # 目录树缓存 TTL（秒）
    ttl_thumb: int = 86400,                   # 缩略图缓存 TTL（秒）
    ttl_tile: int = 3600                      # 切片缓存 TTL（秒）
)
```

#### ThumbnailConfig

缩略图配置

```python
ThumbnailConfig(
    max_px: int = 512,           # 最大尺寸（像素）
    prefer_associated: bool = True  # 优先使用关联图像
)
```

#### ServerConfig

服务器配置

```python
ServerConfig(
    host: str = "0.0.0.0",       # 监听地址
    port: int = 8010,            # 监听端口
    workers: int = 1,            # 工作进程数
    reload: bool = False,        # 自动重载（开发模式）
    log_level: LogLevel = LogLevel.INFO,  # 日志级别
    cors_origins: List[str] = ["*"]  # CORS 允许的源
)
```

---

## 🎯 使用示例

### 示例 1: 基本查看器

```python
from wsi_sdk import WSIViewer

viewer = WSIViewer("./data")
viewer.launch()
```

### 示例 2: 自定义端口和标签

```python
from wsi_sdk import WSIViewer, ServerConfig

server_cfg = ServerConfig(port=9000)
viewer = WSIViewer(
    data_dir="./slides",
    label="TCGA Slides",
    server=server_cfg
)
viewer.launch(auto_open=True)
```

### 示例 3: 启用 Redis 缓存

```python
from wsi_sdk import WSIViewer, CacheConfig

cache_cfg = CacheConfig(
    enabled=True,
    redis_url="redis://localhost:6379/0",
    ttl_thumb=86400
)

viewer = WSIViewer(
    data_dir="./data",
    cache=cache_cfg
)
viewer.launch()
```

### 示例 4: 多 worker 生产部署

```python
from wsi_sdk import WSIViewer, ServerConfig

server_cfg = ServerConfig(
    host="0.0.0.0",
    port=8010,
    workers=4,  # 4 个工作进程
    log_level="warning"
)

viewer = WSIViewer(
    data_dir="/data/slides",
    server=server_cfg
)
viewer.launch(wait=True)
```

### 示例 5: 开发模式（自动重载）

```python
from wsi_sdk import WSIViewer, ServerConfig

server_cfg = ServerConfig(reload=True)
viewer = WSIViewer(
    data_dir="./data",
    server=server_cfg
)
viewer.launch()
```

### 示例 6: 临时查看器（上下文管理器）

```python
from wsi_sdk import WSIViewer

def process_slides():
    with WSIViewer("./temp_slides", port=8888) as viewer:
        print(f"View slides at: {viewer.url}")
        
        # 处理幻灯片...
        do_something()
        
    # 服务器已自动停止
    print("Done!")
```

### 示例 7: 工厂函数快速创建

```python
from wsi_sdk import create_viewer

viewer = create_viewer(
    "./data",
    port=9000,
    enable_cache=True,
    thumbnail_size=1024,
    auto_open=True
)
viewer.launch(wait=True)
```

---

## 💻 命令行使用

### 基本命令

```bash
wsi-viewer /path/to/slides
```

### 自定义端口

```bash
wsi-viewer /path/to/slides --port 9000
```

### 启用缓存

```bash
wsi-viewer /path/to/slides --enable-cache --redis-url redis://localhost:6379/0
```

### 多 worker

```bash
wsi-viewer /path/to/slides --workers 4
```

### 自动打开浏览器

```bash
wsi-viewer /path/to/slides --open-browser
```

### 开发模式

```bash
wsi-viewer /path/to/slides --reload --log-level debug
```

### 完整示例

```bash
wsi-viewer /data/slides \
  --label "My Collection" \
  --port 9000 \
  --workers 4 \
  --enable-cache \
  --thumbnail-size 1024 \
  --open-browser \
  --log-level info
```

---

## 🔧 集成示例

### Flask 应用集成

```python
from flask import Flask
from wsi_sdk import WSIViewer
import threading

app = Flask(__name__)

# 在后台启动 WSI Viewer
def start_viewer():
    viewer = WSIViewer("./slides", port=8010)
    viewer.launch(wait=True)

threading.Thread(target=start_viewer, daemon=True).start()

@app.route('/')
def index():
    return '''
    <h1>My Application</h1>
    <p><a href="http://localhost:8010" target="_blank">Open WSI Viewer</a></p>
    '''

if __name__ == '__main__':
    app.run(port=5000)
```

### Django 集成

```python
# settings.py
WSI_VIEWER_CONFIG = {
    'data_dir': '/data/slides',
    'port': 8010,
    'enable_cache': True
}

# management/commands/start_wsi_viewer.py
from django.core.management.base import BaseCommand
from wsi_sdk import WSIViewer

class Command(BaseCommand):
    help = 'Start WSI Viewer server'
    
    def handle(self, *args, **options):
        from django.conf import settings
        config = settings.WSI_VIEWER_CONFIG
        
        viewer = WSIViewer(**config)
        self.stdout.write(f'Starting WSI Viewer at {viewer.url}')
        viewer.launch(wait=True)
```

### Jupyter Notebook 集成

```python
from wsi_sdk import WSIViewer
from IPython.display import IFrame

# 启动服务器
viewer = WSIViewer("./slides", port=8010)
viewer.launch(wait=False)

# 在 notebook 中嵌入查看器
IFrame(viewer.url, width='100%', height=600)
```

---

## 📊 性能优化

### 1. 启用 Redis 缓存

```python
from wsi_sdk import WSIViewer, CacheConfig

cache_cfg = CacheConfig(
    enabled=True,
    redis_url="redis://localhost:6379/0",
    ttl_tree=120,      # 目录树缓存 2 分钟
    ttl_thumb=86400,   # 缩略图缓存 24 小时
    ttl_tile=7200      # 切片缓存 2 小时
)

viewer = WSIViewer("./data", cache=cache_cfg)
```

### 2. 调整 Worker 数量

```python
from wsi_sdk import WSIViewer, ServerConfig

# CPU 核心数 × 2 + 1
import os
num_workers = os.cpu_count() * 2 + 1

server_cfg = ServerConfig(workers=num_workers)
viewer = WSIViewer("./data", server=server_cfg)
```

### 3. 优化缩略图大小

```python
from wsi_sdk import WSIViewer, ThumbnailConfig

# 较小的缩略图 = 更快的加载速度
thumb_cfg = ThumbnailConfig(max_px=256)

viewer = WSIViewer("./data", thumbnails=thumb_cfg)
```

---

## 🐛 故障排除

### 问题 1: 端口已被占用

```python
# 解决方案：使用不同端口
viewer = WSIViewer("./data", port=9000)
```

### 问题 2: 找不到数据目录

```python
# 确保路径存在且是目录
from pathlib import Path
data_path = Path("./slides").resolve()
print(f"Path exists: {data_path.exists()}")
print(f"Is directory: {data_path.is_dir()}")

viewer = WSIViewer(data_path)
```

### 问题 3: Redis 连接失败

```python
# 检查 Redis 是否运行
import redis
r = redis.Redis(host='localhost', port=6379)
print(r.ping())  # 应该返回 True

# 或者禁用缓存
viewer = WSIViewer("./data", cache=None)
```

### 问题 4: 浏览器未自动打开

```python
# 手动打开
viewer = WSIViewer("./data")
viewer.launch()
viewer.open_browser()
```

---

## 📝 最佳实践

### 1. 生产环境配置

```python
from wsi_sdk import WSIViewer, CacheConfig, ServerConfig

# 生产配置
cache_cfg = CacheConfig(enabled=True)
server_cfg = ServerConfig(
    workers=4,
    log_level="warning",
    reload=False
)

viewer = WSIViewer(
    data_dir="/data/slides",
    cache=cache_cfg,
    server=server_cfg
)
viewer.launch(wait=True)
```

### 2. 开发环境配置

```python
from wsi_sdk import WSIViewer, ServerConfig

# 开发配置
server_cfg = ServerConfig(
    reload=True,
    log_level="debug"
)

viewer = WSIViewer(
    data_dir="./dev_data",
    server=server_cfg,
    auto_open=True
)
viewer.launch()
```

### 3. 资源清理

```python
# 始终使用上下文管理器或在 finally 中停止
try:
    viewer = WSIViewer("./data")
    viewer.launch()
    # 执行操作
finally:
    viewer.stop()
```

---

## 🔗 相关资源

- [GitHub Repository](https://github.com/your-repo/wsi-viewer)
- [API Documentation](http://localhost:8010/docs)
- [Issue Tracker](https://github.com/your-repo/wsi-viewer/issues)

---

## 📄 许可证

MIT License - 详见 LICENSE 文件

---

**版本**: 2.0.0  
**最后更新**: 2026-05-02  
**作者**: WSI Viewer Team

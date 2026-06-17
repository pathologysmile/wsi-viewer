# WSI Viewer SDK 使用指南

## 安装

### 从本地安装

```bash
cd D:\wsi-viewer-main
pip install -e .
```

### 从 PyPI 安装（发布后）

```bash
pip install wsi-viewer-sdk
```

## 快速开始

### 方法 1: Python 代码

```python
from wsi_sdk import WSIServer

# 创建并启动服务器
server = WSIServer(
    data_dir="/path/to/your/slides",  # 你的 WSI 文件目录
    label="My Slides",
    port=8010
)

server.start()

print(f"访问: {server.get_url()}")

# 保持运行
import time
while True:
    time.sleep(1)
```

### 方法 2: 命令行

```bash
wsi-viewer /path/to/your/slides
```

或者自定义端口：

```bash
wsi-viewer /path/to/your/slides --port 9000
```

## API 参考

### WSIServer 类

#### 初始化参数

```python
WSIServer(
    data_dir: str | Path,          # WSI 文件目录路径（必需）
    label: str = "My Slides",      # 显示名称
    host: str = "0.0.0.0",         # 服务器地址
    port: int = 8010,              # 服务器端口
    enable_cache: bool = False,    # 是否启用 Redis 缓存
    redis_url: str = None,         # Redis URL
    extensions: list = None,       # 支持的文件扩展名
    exclude: list = None,          # 排除的模式
    thumbnail_max_px: int = 512,   # 缩略图最大尺寸
    workers: int = 1,              # 工作进程数
    log_level: str = "info"        # 日志级别
)
```

#### 方法

- `start(blocking=False)` - 启动服务器
  - `blocking=True`: 阻塞模式，服务器在前台运行
  - `blocking=False`: 后台模式，服务器在后台线程运行

- `stop()` - 停止服务器

- `get_url()` - 获取服务器 URL

- `is_running` (属性) - 检查服务器是否正在运行

### quick_start 函数

快速启动服务器的便捷函数：

```python
from wsi_sdk import quick_start

quick_start(
    data_dir="/path/to/slides",
    port=8010,
    workers=4
)
```

## 使用示例

### 基本用法

```python
from wsi_sdk import WSIServer

server = WSIServer(data_dir="D:/data/slides")
server.start()

print(f"服务器运行在: {server.get_url()}")
```

### 上下文管理器

```python
from wsi_sdk import WSIServer

with WSIServer(data_dir="D:/data/slides", port=8010) as server:
    print(f"访问: {server.get_url()}")
    # 服务器会在退出 with 块时自动停止
```

### 启用缓存

```python
server = WSIServer(
    data_dir="D:/data/slides",
    enable_cache=True,
    redis_url="redis://localhost:6379/0"
)
server.start()
```

### 多工作进程

```python
server = WSIServer(
    data_dir="D:/data/slides",
    workers=4  # 使用 4 个工作进程
)
server.start()
```

### 自定义配置

```python
server = WSIServer(
    data_dir="D:/data/slides",
    label="研究切片",
    host="127.0.0.1",  # 只监听本地
    port=9000,
    thumbnail_max_px=256,
    exclude=["__pycache__", "*.tmp"],
    extensions=[".svs", ".tif", ".ndpi"],
    log_level="debug"
)
server.start()
```

## 命令行用法

```bash
# 基本用法
wsi-viewer /path/to/slides

# 自定义端口
wsi-viewer /path/to/slides --port 9000

# 多工作进程
wsi-viewer /path/to/slides --workers 4

# 启用缓存
wsi-viewer /path/to/slides --enable-cache --redis-url redis://localhost:6379/0

# 查看所有选项
wsi-viewer --help
```

## 支持的 WSI 格式

默认支持以下格式：
- `.svs` - Aperio
- `.tif`, `.tiff` - TIFF
- `.ndpi` - Hamamatsu
- `.scn` - Leica
- `.mrxs` - MIRAX
- `.bif` - Ventana
- `.czi` - Zeiss
- `.dcm` - DICOM
- `.vms`, `.vmu` - Hamamatsu
- `.svslide` - Sakura

## 性能优化建议

1. **使用多工作进程**: 对于高并发场景，设置 `workers=4` 或更多
2. **启用 Redis 缓存**: 对于大型部署，启用缓存可以显著提高性能
3. **调整缩略图大小**: 较小的缩略图加载更快，但质量较低
4. **使用 SSD**: WSI 文件通常很大，SSD 可以加快读取速度

## 故障排除

### 端口被占用

如果 8010 端口被占用，使用其他端口：

```python
server = WSIServer(data_dir="/path/to/slides", port=9000)
```

### 找不到 WSI 文件

确保：
1. 目录路径正确
2. 文件扩展名在支持列表中
3. 目录有读取权限

### OpenSlide 错误

确保已安装 OpenSlide：

```bash
pip install openslide-python openslide-bin
```

## 更多信息

- 项目主页: https://github.com/KatherLab/wsi-browser
- 问题反馈: GitHub Issues

# WSI Viewer SDK v2.0 - 独立包安装指南

## 📦 概述

WSI Viewer SDK v2.0 已打包为独立的 Python 包，可以安装在任何 Python 环境中使用。安装后，其他应用可以引用此 SDK 而不会修改项目内的任何脚本。

---

## 🎯 关键特性

✅ **独立包** - 完全自包含，不依赖源代码  
✅ **只读访问** - 其他应用只能使用，不能修改源码  
✅ **版本控制** - 明确的版本号（v2.0.0）  
✅ **易于分发** - 支持 pip 安装  
✅ **完整功能** - 包含所有模板、静态文件和依赖  

---

## 📋 生成的包文件

在 `dist/` 目录中生成了两个包文件：

| 文件名 | 类型 | 大小 | 用途 |
|--------|------|------|------|
| `wsi_viewer_sdk-2.0.0-py3-none-any.whl` | Wheel | ~1.9 MB | 快速安装（推荐） |
| `wsi_viewer_sdk-2.0.0.tar.gz` | Source | ~1.9 MB | 源码分发 |

---

## 🚀 安装方法

### 方法 1: 从本地 Wheel 文件安装（推荐）⭐

```bash
# 激活目标环境的虚拟环境
cd /path/to/your/project
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# 安装 wheel 文件
pip install D:\wsi-viewer\dist\wsi_viewer_sdk-2.0.0-py3-none-any.whl
```

### 方法 2: 从本地源码包安装

```bash
pip install D:\wsi-viewer\dist\wsi_viewer_sdk-2.0.0.tar.gz
```

### 方法 3: 从 PyPI 安装（发布后）

```bash
pip install wsi-viewer-sdk
```

### 方法 4: 开发模式安装（仅用于本项目）

```bash
# 仅在需要修改源码时使用
cd D:\wsi-viewer
pip install -e .
```

---

## 💻 在其他项目中使用

### 示例 1: 基本使用

```python
# 在任何 Python 项目中
from wsi_sdk import WSIViewer

# 创建查看器
viewer = WSIViewer("/path/to/your/slides")
viewer.launch()

# 访问 http://localhost:8010
```

### 示例 2: Flask 应用集成

```python
# your_flask_app/app.py
from flask import Flask
from wsi_sdk import WSIViewer
import threading

app = Flask(__name__)

def start_wsi_viewer():
    viewer = WSIViewer("/data/slides", port=8010)
    viewer.launch(wait=True)

# 在后台启动
threading.Thread(target=start_wsi_viewer, daemon=True).start()

@app.route('/')
def index():
    return '''
    <h1>My Application</h1>
    <a href="http://localhost:8010" target="_blank">Open WSI Viewer</a>
    '''

if __name__ == '__main__':
    app.run(port=5000)
```

### 示例 3: Django 集成

```python
# your_django_project/settings.py
INSTALLED_APPS = [
    # ...
    'wsi_sdk',  # 如果需要
]

# your_django_project/management/commands/start_wsi_viewer.py
from django.core.management.base import BaseCommand
from wsi_sdk import WSIViewer

class Command(BaseCommand):
    help = 'Start WSI Viewer'
    
    def handle(self, *args, **options):
        viewer = WSIViewer("/data/slides")
        viewer.launch(wait=True)
```

### 示例 4: Jupyter Notebook

```python
# your_notebook.ipynb
from wsi_sdk import WSIViewer
from IPython.display import IFrame

viewer = WSIViewer("./slides", port=8010)
viewer.launch(wait=False)

# 嵌入查看器
IFrame(viewer.url, width='100%', height=600)
```

---

## 🔒 保护机制

### 为什么其他应用不能修改源码？

1. **安装包是只读的**
   - Wheel 包安装到 `site-packages/` 目录
   - 该目录通常是只读的（需要管理员权限才能修改）
   - 正常使用时不会修改包内容

2. **分离的运行时**
   - 每个项目有自己的虚拟环境
   - SDK 安装在各自的 `site-packages/` 中
   - 不同项目的 SDK 实例互不影响

3. **配置隔离**
   - 每个应用提供自己的数据目录
   - 配置文件在运行时生成（临时文件）
   - 不会修改原始包的配置

### 如何确保不被修改？

✅ **不要使用开发模式**（`pip install -e .`）  
✅ **使用虚拟环境**隔离不同项目  
✅ **不要直接修改 site-packages/** 中的文件  
✅ **只在原项目目录中修改源码**  

---

## 📊 包内容

安装的包包含以下内容：

```
site-packages/
├── app/                    # 后端应用
│   ├── __init__.py
│   ├── main.py            # FastAPI 应用
│   ├── config.py          # 配置管理
│   ├── cache.py           # 缓存系统
│   ├── dz.py              # Deep Zoom 支持
│   ├── models.py          # 数据模型
│   ├── thumbs.py          # 缩略图生成
│   ├── static/            # 静态文件
│   │   ├── js/
│   │   │   ├── vue.global.prod.js
│   │   │   └── openseadragon.min.js
│   │   └── *.svg, *.jpg
│   └── templates/         # HTML 模板
│       ├── index.html
│       ├── nifti_viewer.html
│       └── ...
├── wsi_sdk/               # SDK 接口
│   └── __init__.py        # WSIViewer 类
└── wsi_viewer_sdk-2.0.0.dist-info/  # 元数据
```

---

## 🔄 更新 SDK

### 检查当前版本

```python
import wsi_sdk
print(wsi_sdk.__version__)  # 输出: 2.0.0
```

### 升级到新版本

```bash
# 卸载旧版本
pip uninstall wsi-viewer-sdk

# 安装新版本
pip install path/to/new/wsi_viewer_sdk-2.x.x-py3-none-any.whl
```

---

## 🛠️ 构建新版本的 SDK

如果您修改了源代码并想发布新版本：

### 步骤 1: 更新版本号

编辑 `pyproject.toml`:
```toml
[project]
version = "2.1.0"  # 新版本号
```

编辑 `wsi_sdk/__init__.py`:
```python
__version__ = "2.1.0"
```

### 步骤 2: 清理旧构建

```bash
cd D:\wsi-viewer
Remove-Item -Recurse -Force build, dist, *.egg-info
```

### 步骤 3: 重新构建

```bash
python -m build --outdir dist
```

### 步骤 4: 测试新包

```bash
# 在新虚拟环境中测试
python -m venv test_env
test_env\Scripts\activate
pip install dist/wsi_viewer_sdk-2.1.0-py3-none-any.whl

# 运行测试
python -c "from wsi_sdk import WSIViewer; print('OK')"
```

---

## 📝 依赖关系

SDK 会自动安装以下依赖：

```
fastapi
uvicorn[standard]
Pillow
openslide-python
openslide-bin
jinja2
python-multipart
pydantic_settings
pyyaml
redis (optional)
```

---

## ❓ 常见问题

### Q1: 安装后找不到模块？

```bash
# 确保虚拟环境已激活
.venv\Scripts\activate

# 检查安装
pip list | findstr wsi

# 重新安装
pip uninstall wsi-viewer-sdk
pip install path/to/wheel
```

### Q2: 如何确认是独立安装而非开发模式？

```python
import wsi_sdk
print(wsi_sdk.__file__)
# 应该指向 site-packages 目录，而不是原项目目录
```

### Q3: 多个项目可以使用同一个 SDK 吗？

是的！每个项目在自己的虚拟环境中安装 SDK，互不影响。

### Q4: 如何完全卸载？

```bash
pip uninstall wsi-viewer-sdk
```

### Q5: 可以在没有网络的环境中安装吗？

可以！Wheel 文件包含所有必要的 Python 代码，可以离线安装：

```bash
pip install --no-index --find-links=./dist wsi-viewer-sdk
```

---

## 🎓 最佳实践

### 1. 始终使用虚拟环境

```bash
# 为每个项目创建独立的虚拟环境
python -m venv myproject_env
myproject_env\Scripts\activate
pip install wsi-viewer-sdk
```

### 2. 在 requirements.txt 中记录版本

```txt
# requirements.txt
wsi-viewer-sdk==2.0.0
```

### 3. 使用固定版本

```bash
# 避免自动升级导致的不兼容
pip install wsi_viewer_sdk-2.0.0-py3-none-any.whl
```

### 4. 文档化依赖

在项目的 README 中说明：

```markdown
## Dependencies

This project uses WSI Viewer SDK v2.0.0 for whole-slide image viewing.

Install with:
```bash
pip install wsi_viewer_sdk-2.0.0-py3-none-any.whl
```
```

---

## 📞 技术支持

如果遇到问题：

1. 检查版本兼容性
2. 查看错误日志
3. 参考 [SDK_USAGE_GUIDE.md](SDK_USAGE_GUIDE.md)
4. 提交 Issue 到 GitHub

---

## 📄 许可证

MIT License - 详见 LICENSE 文件

---

**版本**: 2.0.0  
**构建日期**: 2026-05-02  
**包大小**: ~1.9 MB  
**Python 要求**: >=3.10,<4.0

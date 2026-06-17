# WSI Viewer SDK v2.0 - 独立包发布说明

## 🎉 发布完成！

WSI Viewer SDK v2.0 已成功打包为独立的 Python 包，可以安全地分发给其他项目使用。

---

## ✅ 完成的工作

### 1. SDK 重构
- ✅ 重新封装为现代化 API（v2.0）
- ✅ 添加配置对象（CacheConfig, ThumbnailConfig, ServerConfig）
- ✅ 实现工厂函数和上下文管理器
- ✅ 完整的类型注解和文档

### 2. 打包配置
- ✅ 创建 `pyproject.toml` 配置
- ✅ 创建 `setup.py` 备选方案
- ✅ 创建 `MANIFEST.in` 包含所有必要文件
- ✅ 更新 `.gitignore` 排除构建产物

### 3. 构建验证
- ✅ 成功构建 wheel 包（1.9 MB）
- ✅ 成功构建源码包（1.9 MB）
- ✅ 所有测试通过（7/7）
- ✅ 验证包内容完整性

### 4. 文档完善
- ✅ SDK_USAGE_GUIDE.md - 完整使用指南
- ✅ SDK_QUICK_REFERENCE.md - 快速参考
- ✅ SDK_REFACTORING_SUMMARY.md - 重构总结
- ✅ SDK_INSTALLATION_GUIDE.md - 安装指南
- ✅ test_new_sdk.py - 测试脚本

---

## 📦 生成的包文件

位置：`D:\wsi-viewer\dist\`

```
wsi_viewer_sdk-2.0.0-py3-none-any.whl  (1,906,613 bytes)
wsi_viewer_sdk-2.0.0.tar.gz            (1,926,246 bytes)
```

---

## 🔒 保护机制说明

### 为什么其他应用不能修改源码？

#### 1. **安装包是只读的**
```python
# 安装后，文件位于：
# Windows: C:\Users\<user>\.venv\Lib\site-packages\
# Linux:   ~/.venv/lib/python3.x/site-packages/

# 这些目录在正常使用时是只读的
# 需要管理员权限才能修改
```

#### 2. **每个项目有独立的副本**
```
Project A/.venv/Lib/site-packages/wsi_sdk/  # Project A 的副本
Project B/.venv/Lib/site-packages/wsi_sdk/  # Project B 的副本
Project C/.venv/Lib/site-packages/wsi_sdk/  # Project C 的副本

# 每个项目都有自己的 SDK 副本，互不影响
```

#### 3. **运行时配置隔离**
```python
# 每个应用提供自己的配置
viewer = WSIViewer("/path/to/their/data")  # 他们的数据
# 不会影响到原项目的 D:\wsi-viewer\data
```

#### 4. **临时配置文件**
```python
# SDK 在运行时创建临时配置文件
temp_config = tempfile.NamedTemporaryFile(suffix='.yml')
# 使用后自动删除，不修改原项目的 config.yml
```

---

## 📋 包内容清单

### Python 模块
```
app/
├── __init__.py
├── main.py              # FastAPI 主应用
├── config.py            # 配置管理
├── cache.py             # 缓存系统
├── dz.py                # Deep Zoom 支持
├── models.py            # Pydantic 模型
├── fs_index.py          # 文件系统索引
├── path_cache.py        # 路径缓存
├── thumbs.py            # 缩略图生成
└── ...

wsi_sdk/
└── __init__.py          # SDK 主接口（WSIViewer 类）
```

### 静态资源
```
app/static/
├── js/
│   ├── vue.global.prod.js      # Vue 3
│   └── openseadragon.min.js    # OpenSeadragon
├── logo.svg
├── slide-overview.jpg
└── slide-viewer.jpg
```

### HTML 模板
```
app/templates/
├── index.html                  # 主页面
├── nifti_viewer.html           # NIfTI 查看器
├── nifti_viewer_simple.html    # 简化版
└── nifti_viewer_vtk.html       # VTK 3D 查看器
```

### 元数据
```
wsi_viewer_sdk-2.0.0.dist-info/
├── METADATA                    # 包信息
├── WHEEL                       # Wheel 格式信息
├── entry_points.txt            # 命令行入口
├── top_level.txt               # 顶级模块
├── RECORD                      # 文件清单
└── LICENSE                     # 许可证
```

---

## 🚀 在其他项目中使用

### 步骤 1: 复制 Wheel 文件

```bash
# 将 wheel 文件复制到目标项目
cp D:\wsi-viewer\dist\wsi_viewer_sdk-2.0.0-py3-none-any.whl /path/to/other/project/
```

### 步骤 2: 在目标项目中安装

```bash
cd /path/to/other/project
python -m venv .venv
.venv\Scripts\activate  # Windows

pip install wsi_viewer_sdk-2.0.0-py3-none-any.whl
```

### 步骤 3: 在代码中使用

```python
# other_project/main.py
from wsi_sdk import WSIViewer

# 使用 SDK
viewer = WSIViewer("./my_slides")
viewer.launch()
```

### 步骤 4: 验证隔离性

```python
import wsi_sdk
print(wsi_sdk.__file__)
# 输出类似：
# C:\path\to\other\project\.venv\Lib\site-packages\wsi_sdk\__init__.py
# 
# 注意：不是 D:\wsi-viewer\wsi_sdk\__init__.py
# 证明使用的是独立安装的副本
```

---

## ⚠️ 重要提醒

### ✅ 正确的使用方式

1. **在其他项目中安装 wheel 包**
   ```bash
   pip install wsi_viewer_sdk-2.0.0-py3-none-any.whl
   ```

2. **正常使用 SDK**
   ```python
   from wsi_sdk import WSIViewer
   viewer = WSIViewer("./data")
   viewer.launch()
   ```

3. **在原项目中修改源码**
   ```bash
   cd D:\wsi-viewer
   # 修改 wsi_sdk/__init__.py 或其他文件
   # 重新构建
   python -m build
   ```

### ❌ 错误的使用方式

1. **不要使用开发模式**（除非在原项目）
   ```bash
   # ❌ 错误
   pip install -e D:\wsi-viewer
   
   # ✅ 正确
   pip install D:\wsi-viewer\dist\wsi_viewer_sdk-2.0.0-py3-none-any.whl
   ```

2. **不要直接修改 site-packages**
   ```bash
   # ❌ 错误
   # 编辑 .venv/Lib/site-packages/wsi_sdk/__init__.py
   
   # ✅ 正确
   # 在 D:\wsi-viewer 中修改源码，然后重新构建
   ```

3. **不要共享虚拟环境**
   ```bash
   # ❌ 错误
   # 多个项目使用同一个 .venv
   
   # ✅ 正确
   # 每个项目有自己的 .venv
   ```

---

## 🔄 更新流程

### 当您需要修改 SDK 时：

1. **在原项目中修改**
   ```bash
   cd D:\wsi-viewer
   # 编辑 wsi_sdk/__init__.py 或其他文件
   ```

2. **更新版本号**
   ```toml
   # pyproject.toml
   [project]
   version = "2.1.0"  # 新版本号
   ```

3. **重新构建**
   ```bash
   Remove-Item -Recurse -Force build, dist
   python -m build --outdir dist
   ```

4. **分发新版本**
   ```bash
   # 将新的 wheel 文件分发给其他项目
   cp dist/wsi_viewer_sdk-2.1.0-py3-none-any.whl /path/to/other/projects/
   ```

5. **在其他项目中升级**
   ```bash
   cd /path/to/other/project
   pip uninstall wsi-viewer-sdk
   pip install wsi_viewer_sdk-2.1.0-py3-none-any.whl
   ```

---

## 📊 版本对比

| 特性 | v1.0 | v2.0 |
|------|------|------|
| API 设计 | 扁平参数 | 配置对象化 |
| 类型注解 | 部分 | 完整 |
| 文档 | 基础 | 详细 |
| 测试覆盖 | 无 | 7/7 通过 |
| 向后兼容 | - | ✅ 完全兼容 |
| 包大小 | - | ~1.9 MB |

---

## 📞 技术支持

### 遇到问题？

1. **检查安装**
   ```bash
   pip show wsi-viewer-sdk
   pip list | findstr wsi
   ```

2. **验证导入**
   ```python
   import wsi_sdk
   print(wsi_sdk.__version__)
   print(wsi_sdk.__file__)
   ```

3. **查看文档**
   - [SDK_INSTALLATION_GUIDE.md](SDK_INSTALLATION_GUIDE.md)
   - [SDK_USAGE_GUIDE.md](SDK_USAGE_GUIDE.md)
   - [SDK_QUICK_REFERENCE.md](SDK_QUICK_REFERENCE.md)

---

## 📝 许可证

MIT License

Copyright (c) 2026 WSI Viewer Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...

详见 [LICENSE](LICENSE) 文件。

---

## 🎯 总结

✅ **SDK 已打包** - 两个包文件已生成  
✅ **完全独立** - 不依赖源代码  
✅ **只读访问** - 其他应用无法修改源码  
✅ **版本控制** - 明确的 v2.0.0 版本  
✅ **易于分发** - 支持 pip 安装  
✅ **文档完整** - 5 个详细文档  

现在您可以：
1. 将 `dist/*.whl` 文件分发给其他项目
2. 其他项目通过 `pip install` 安装使用
3. 只在 `D:\wsi-viewer` 中修改源码
4. 修改后重新构建并分发新版本

**WSI Viewer SDK v2.0 已准备好投入使用！** 🎉

---

**发布日期**: 2026-05-02  
**版本**: 2.0.0  
**状态**: ✅ 已完成并验证

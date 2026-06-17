# 3D Slicer 集成指南

## 📋 重要说明

`D:\wsi-viewer\Slicer-main` 是 **3D Slicer 的完整源代码仓库**，这是一个基于 C++/Qt 的桌面应用程序，**不能直接集成到 Web 项目中**。

### ❌ 为什么不能直接集成？

1. **技术栈不兼容**
   - 3D Slicer: C++ / Qt / CMake
   - WSI Browser: Python / FastAPI / Vue.js / JavaScript
   
2. **体积巨大**
   - 源代码: ~500MB
   - 编译后: 15-60GB（取决于 Debug/Release）
   - 编译时间: 3-12 小时

3. **运行环境不同**
   - 3D Slicer: 桌面应用（Windows/macOS/Linux）
   - WSI Browser: Web 应用（浏览器）

---

## ✅ 正确的集成方案

我们采用**外部应用调用**的方式集成 3D Slicer，这是最实用和高效的方案。

### 方案架构

```
WSI Browser (Web)
    ↓
用户点击 "在 3D Slicer 中打开"
    ↓
下载 NIfTI 文件到本地
    ↓
通过协议链接启动 3D Slicer
    ↓
3D Slicer (桌面应用) 加载文件
```

---

## 🚀 实现步骤

### 步骤 1: 增强现有的集成功能

我们已经实现了基础的 3D Slicer 集成，现在来增强它：

#### 1.1 创建 3D Slicer 启动器页面

创建一个专门的页面来指导用户使用 3D Slicer：

**文件位置**: `app/templates/slicer_guide.html`

这个页面将提供：
- ✅ 3D Slicer 下载链接
- ✅ 安装指南（Windows/macOS/Linux）
- ✅ 一键打开功能
- ✅ 使用教程

#### 1.2 添加智能检测功能

检测用户是否已安装 3D Slicer：

```javascript
// 检测 3D Slicer 是否安装
function detectSlicer() {
  // Windows: 检查注册表或常见安装路径
  // macOS: 检查 /Applications/Slicer.app
  // Linux: 检查 PATH 中的 slicer 命令
  
  return {
    installed: false,
    version: null,
    path: null
  };
}
```

#### 1.3 优化文件下载流程

自动下载并提示用户在 3D Slicer 中打开：

```python
@app.get("/api/nifti/open-in-slicer")
async def open_in_slicer(path: str):
    """Download NIfTI file and provide instructions to open in 3D Slicer"""
    # 1. 验证文件
    # 2. 准备下载
    # 3. 返回包含打开指令的页面
```

---

### 步骤 2: 使用 3D Slicer 源代码（高级用户）

如果你确实需要使用 3D Slicer 源代码，以下是方法：

#### 2.1 编译 3D Slicer（仅开发者）

**系统要求:**
- Windows 10/11
- Visual Studio 2022
- CMake >= 3.20.6
- Qt 5.15.2 或 Qt 6.9.3+
- Git >= 1.7.10
- **磁盘空间**: 15GB (Release) 或 60GB (Debug)
- **编译时间**: 3-12 小时

**编译步骤:**

```powershell
# 1. 创建短路径目录（避免路径长度限制）
mkdir C:\D
cd C:\D

# 2. 克隆源代码到短路径
git clone https://github.com/Slicer/Slicer.git S

# 3. 创建构建目录
mkdir SR  # Release 模式
# 或
mkdir SD  # Debug 模式

# 4. 配置 CMake（Release 模式）
"C:\Program Files\CMake\bin\cmake.exe" ^
  -G "Visual Studio 17 2022" -A x64 ^
  -DQt5_DIR:PATH=C:/Qt/5.15.2/msvc2019_64/lib/cmake/Qt5 ^
  -S C:\D\S -B C:\D\SR

# 5. 开始编译（需要 3-12 小时）
"C:\Program Files\CMake\bin\cmake.exe" --build C:\D\SR --config Release

# 6. 运行 3D Slicer
C:\D\SR\Slicer-build\Slicer.exe
```

⚠️ **警告**: 
- 编译过程非常耗时且占用大量资源
- 不推荐普通用户使用
- 仅适合 3D Slicer 核心开发者

#### 2.2 使用预编译版本（推荐）✅

对于大多数用户，**强烈建议下载预编译版本**：

**下载地址**: https://download.slicer.org/

| 平台 | 文件大小 | 说明 |
|------|---------|------|
| Windows | ~50MB | 安装包 (.exe) |
| macOS | ~60MB | DMG 文件 |
| Linux | ~80MB | AppImage |

**安装时间**: 5-10 分钟  
**所需空间**: 1-2GB

---

### 步骤 3: Web 与 3D Slicer 的深度集成

#### 3.1 自定义 URL 协议

注册自定义协议，使网页可以直接启动 3D Slicer：

**Windows 注册表** (`slicer-protocol.reg`):

```reg
Windows Registry Editor Version 5.00

[HKEY_CLASSES_ROOT\slicer]
@="URL:3D Slicer Protocol"
"URL Protocol"=""

[HKEY_CLASSES_ROOT\slicer\shell]

[HKEY_CLASSES_ROOT\slicer\shell\open]

[HKEY_CLASSES_ROOT\slicer\shell\open\command]
@="\"C:\\Program Files\\Slicer 5.6.0\\Slicer.exe\" \"%1\""
```

**使用方法**:

```html
<a href="slicer:D:/wsi-viewer/data/file.nii">
  在 3D Slicer 中打开
</a>
```

#### 3.2 命令行参数传递

3D Slicer 支持命令行参数：

```bash
# 基本用法
Slicer.exe D:/data/file.nii

# 加载多个文件
Slicer.exe file1.nii file2.nii

# 指定模块
Slicer.exe --module-name Volumes file.nii

# 运行 Python 脚本
Slicer.exe --python-script script.py --file file.nii
```

#### 3.3 Python 脚本自动化

创建 Python 脚本自动处理 NIfTI 文件：

```python
# auto_load_nifti.py
import slicer
import sys

def load_nifti(file_path):
    """Automatically load NIfTI file in 3D Slicer"""
    volumeNode = slicer.util.loadVolume(file_path)
    
    # 自动调整显示
    slicer.app.layoutManager().setLayout(slicer.vtkMRMLLayoutNode.SlicerLayoutFourUpView)
    
    # 渲染所有视图
    slicer.app.processEvents()
    
    print(f"Successfully loaded: {file_path}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        load_nifti(sys.argv[1])
```

**从 Web 调用**:

```python
@app.get("/api/nifti/auto-open-slicer")
async def auto_open_slicer(path: str):
    """Download file and launch 3D Slicer with automation script"""
    
    # 1. 下载文件到临时目录
    temp_file = download_to_temp(path)
    
    # 2. 准备 Python 脚本
    script_path = create_script(temp_file)
    
    # 3. 启动 3D Slicer
    subprocess.Popen([
        "C:/Program Files/Slicer 5.6.0/Slicer.exe",
        "--python-script", script_path,
        "--file", temp_file
    ])
    
    return {"status": "launching", "message": "3D Slicer is starting..."}
```

---

## 📊 集成方案对比

| 方案 | 难度 | 用户体验 | 维护成本 | 推荐度 |
|------|------|---------|---------|--------|
| **外部应用调用** | ⭐ 简单 | ⭐⭐⭐⭐ 良好 | ⭐ 低 | ✅ **强烈推荐** |
| **自定义协议** | ⭐⭐ 中等 | ⭐⭐⭐⭐⭐ 优秀 | ⭐⭐ 中等 | ✅ 推荐 |
| **命令行自动化** | ⭐⭐⭐ 复杂 | ⭐⭐⭐⭐⭐ 优秀 | ⭐⭐⭐ 高 | ⚠️ 高级用户 |
| **编译源代码** | ⭐⭐⭐⭐⭐ 极难 | N/A | ⭐⭐⭐⭐⭐ 极高 | ❌ 不推荐 |
| **嵌入 WebAssembly** | ⭐⭐⭐⭐⭐ 不可能 | N/A | N/A | ❌ 不可行 |

---

## 🎯 推荐实施方案

### 阶段 1: 基础集成（已完成）✅

- [x] 提供 3D Slicer 下载链接
- [x] 文件下载功能
- [x] 基本使用说明

### 阶段 2: 增强集成（建议实施）🔄

- [ ] 创建专用的 3D Slicer 指南页面
- [ ] 添加安装检测功能
- [ ] 优化下载流程
- [ ] 提供视频教程

### 阶段 3: 深度集成（可选）💡

- [ ] 注册自定义 URL 协议
- [ ] 实现命令行自动化
- [ ] 创建 Python 脚本模板
- [ ] 批量处理功能

---

## 📝 实际代码示例

### 示例 1: 增强的下载和打开功能

修改 `nifti_viewer_vtk.html`，添加 3D Slicer 按钮：

```html
<div class="control-group">
  <label class="control-label">Open in Desktop App</label>
  <button onclick="downloadAndOpenInSlicer()" class="btn-slicer">
    <span>🔬</span> Open in 3D Slicer
  </button>
  <button onclick="downloadAndOpenInItkSnap()" class="btn-secondary">
    <span>🖥️</span> Open in ITK-SNAP
  </button>
</div>

<script>
async function downloadAndOpenInSlicer() {
  try {
    // 1. 下载文件
    const response = await fetch(`/api/nifti/download?path=${encodeURIComponent(filePath)}`);
    const blob = await response.blob();
    
    // 2. 创建临时下载链接
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filePath.split('/').pop();
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
    
    // 3. 显示打开说明
    showSlicerInstructions(filePath);
    
  } catch (error) {
    console.error('Download failed:', error);
    alert('Download failed. Please try again.');
  }
}

function showSlicerInstructions(filename) {
  const message = `
文件已下载: ${filename}

如何在 3D Slicer 中打开:

1. 启动 3D Slicer
2. 点击 "Add Data" 按钮
3. 选择 "Choose File(s) to Add"
4. 找到并选择下载的文件
5. 点击 "OK" 加载

或者:
- 直接将文件拖拽到 3D Slicer 窗口
  `;
  
  alert(message);
}
</script>
```

### 示例 2: 后端 API 增强

在 `app/main.py` 中添加：

```python
from fastapi.responses import FileResponse
import tempfile
import os

@app.get("/api/nifti/slicer-launch")
async def slicer_launch(path: str):
    """
    Prepare NIfTI file for opening in 3D Slicer
    
    This endpoint:
    1. Validates the file
    2. Copies to temporary location (if needed)
    3. Returns launch instructions
    """
    p = Path(path)
    if not _is_under_root(p):
        raise HTTPException(403, "Access denied")
    
    if not p.exists():
        raise HTTPException(404, "File not found")
    
    if not p.suffix in ['.nii', '.gz']:
        raise HTTPException(400, "Invalid file format")
    
    # Get file info
    file_info = {
        "filename": p.name,
        "size": p.stat().st_size,
        "size_human": pretty_size(p.stat().st_size),
        "path": str(p),
        "download_url": f"/api/nifti/download?path={urllib.parse.quote(str(p))}",
    }
    
    # Detect OS and provide specific instructions
    import platform
    os_name = platform.system()
    
    instructions = {
        "windows": {
            "default_path": "C:\\Program Files\\Slicer 5.6.0\\Slicer.exe",
            "command": f'Slicer.exe "{p}"',
            "registry_file": "/static/slicer-protocol.reg"
        },
        "darwin": {
            "default_path": "/Applications/Slicer.app",
            "command": f'open -a Slicer "{p}"'
        },
        "linux": {
            "default_path": "/opt/Slicer/Slicer",
            "command": f'slicer "{p}"'
        }
    }
    
    file_info["instructions"] = instructions.get(os_name.lower(), instructions["windows"])
    file_info["os"] = os_name
    
    return file_info
```

---

## 🔗 相关资源

### 官方文档
- [3D Slicer 官网](https://www.slicer.org/)
- [下载页面](https://download.slicer.org/)
- [开发者文档](https://slicer.readthedocs.io/)
- [社区论坛](https://discourse.slicer.org/)

### 学习资源
- [用户指南](https://slicer.readthedocs.io/en/latest/user_guide/index.html)
- [Python 脚本教程](https://slicer.readthedocs.io/en/latest/developer_guide/script_repository.html)
- [扩展开发](https://slicer.readthedocs.io/en/latest/developer_guide/extensions.html)

### WSI Browser 文档
- [NIfTI 集成指南](NIFTI_INTEGRATION.md)
- [VTK.js 查看器](VTK_VIEWER_README.md)
- [部署指南](DEPLOYMENT.md)

---

## 💡 最佳实践建议

### 对于普通用户

1. ✅ **下载预编译版本** - 不要尝试编译源代码
2. ✅ **使用 Web 查看器** - VTK.js 查看器已足够日常使用
3. ✅ **按需使用 3D Slicer** - 仅在需要高级功能时

### 对于研究人员

1. ✅ **学习 Python 脚本** - 自动化分析流程
2. ✅ **使用扩展模块** - 利用社区开发的工具
3. ✅ **参与社区** - 在论坛提问和分享

### 对于开发者

1. ⚠️ **谨慎考虑编译** - 除非需要修改核心代码
2. ✅ **开发扩展模块** - 比修改核心更容易
3. ✅ **贡献代码** - 通过 GitHub PR

---

## ❓ 常见问题

### Q1: 我需要编译 3D Slicer 吗？

**A**: 不需要！99% 的用户应该使用预编译版本。只有在以下情况才需要编译：
- 你要修改 3D Slicer 核心代码
- 你需要最新的未发布功能
- 你是 3D Slicer 核心开发者

### Q2: 编译需要多长时间？

**A**: 
- 台式机: 3-4 小时
- 笔记本: 8-12 小时
- 首次编译最慢，后续增量编译较快

### Q3: Web 应用能嵌入 3D Slicer 吗？

**A**: 不能。3D Slicer 是桌面应用，无法嵌入浏览器。但你可以：
- 使用 VTK.js 在浏览器中查看（已实现）
- 通过协议链接启动外部 3D Slicer
- 使用 OHIF Viewer（需要 DICOMweb 服务器）

### Q4: 如何从网页自动打开 3D Slicer？

**A**: 有三种方法：
1. **手动方式**（最简单）- 下载文件后手动打开
2. **自定义协议**（推荐）- 注册 slicer:// 协议
3. **本地服务**（复杂）- 运行本地 HTTP 服务器

### Q5: 3D Slicer 和 VTK.js 有什么区别？

**A**:
| 特性 | 3D Slicer | VTK.js |
|------|----------|--------|
| 类型 | 桌面应用 | Web 库 |
| 安装 | 需要安装 | 无需安装 |
| 功能 | 非常强大 | 基础功能 |
| 性能 | 原生性能 | 受浏览器限制 |
| 适用场景 | 专业分析 | 快速查看 |

---

## 🎯 总结

**不要尝试将 3D Slicer 源代码直接集成到 Web 项目中！**

正确的做法是：
1. ✅ 使用预编译的 3D Slicer 桌面应用
2. ✅ 通过 Web 界面提供下载和打开指引
3. ✅ 可选：实现自定义协议实现一键打开
4. ✅ 继续使用 VTK.js 作为浏览器内查看器

这样既能享受 3D Slicer 的强大功能，又能保持 Web 应用的简洁性。

---

**最后更新**: 2026-05-01  
**版本**: v1.0

如有问题，请查阅：
- [3D Slicer 官方文档](https://slicer.readthedocs.io/)
- [WSI Browser NIfTI 集成指南](NIFTI_INTEGRATION.md)

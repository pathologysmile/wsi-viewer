# NIfTI/DICOM 集成指南

## 📋 概述

WSI Viewer 现已支持 **NIfTI (.nii, .nii.gz)** 和 **DICOM** 医学影像文件的完整 3D 查看功能。

### ✅ 已实现功能

- ✓ NIfTI 文件自动检测
- ✓ **浏览器内 3D 可视化（VTK.js + ITK-WASM）**
- ✓ 2D 切片浏览（轴向/冠状面/矢状面）
- ✓ 窗宽窗位调整
- ✓ 缩放和平移交互
- ✓ 文件元数据读取
- ✓ 文件下载
- ✓ 与桌面应用集成（ITK-SNAP、3D Slicer）
- ✓ 安全的路径验证

### ⚠️ 当前限制

- VTK.js 首次加载需要下载约 2MB 的库文件
- 大文件（>100MB）可能需要较长加载时间
- OHIF Viewer 集成仍在计划中（需要 DICOMweb 服务器）

---

## 🚀 快速开始

### 1. 启动服务器

```powershell
cd D:\wsi-viewer
.\start.ps1
```

### 2. 访问应用

打开浏览器访问：http://localhost:8010

### 3. 查看 NIfTI 文件

1. 在左侧文件树中导航到包含 `.nii` 文件的目录
2. 点击 `.nii` 或 `.nii.gz` 文件
3. **VTK.js 3D 查看器**会在新标签页中打开
4. 使用左侧控制面板：
   - 🔄 切换视图模式（Axial/Coronal/Sagittal）
   - 📊 调整切片位置
   - 🎨 调整窗宽窗位
   - 🔍 鼠标滚轮缩放，左键拖动平移
5. 也可以下载文件或用桌面应用打开

---

## 🔧 API 端点

### 获取 NIfTI 元数据

```http
GET /api/nifti/meta?path=/path/to/file.nii
```

**响应示例：**
```json
{
  "filename": "Brats18_2013_2_1_t1.nii",
  "path": "D:/wsi-viewer/data/Brats18_2013_2_1_t1.nii",
  "size": 17856512,
  "size_human": "17.0 MB",
  "modified": 1234567890.0,
  "format": "NIfTI-1",
  "dimensions": [256, 256, 155],
  "voxel_sizes": [1.0, 1.0, 1.2],
  "data_type": "float32"
}
```

### 下载 NIfTI 文件

```http
GET /api/nifti/download?path=/path/to/file.nii
```

### NIfTI 查看器页面

```http
GET /nifti-viewer?path=/path/to/file.nii
```

---

## 💡 使用桌面应用查看

### ITK-SNAP（推荐用于标注）

**下载地址：** http://www.itksnap.org/

**特点：**
- 轻量级，启动快
- 优秀的分割标注工具
- 支持多模态图像配准
- 免费开源

**使用方法：**
1. 从 WSI Viewer 下载 `.nii` 文件
2. 打开 ITK-SNAP
3. File → Open Main Image...
4. 选择下载的 `.nii` 文件

### 3D Slicer（功能最强大）

**下载地址：** https://download.slicer.org/

**特点：**
- 完整的 3D 可视化工具
- 丰富的扩展模块
- 支持 Python 脚本
- 专业医学影像分析

**使用方法：**
1. 从 WSI Viewer 下载 `.nii` 文件
2. 打开 3D Slicer
3. Add Data → Choose File(s) to Add
4. 选择下载的 `.nii` 文件
5. 点击 OK 加载

---

## 🔨 高级配置

### 安装 nibabel（可选）

如果需要更详细的 NIfTI 元数据，可以安装 `nibabel` 库：

```bash
uv pip install nibabel
```

安装后，`/api/nifti/meta` 端点将返回：
- 精确的维度信息
- 体素间距（voxel sizes）
- 数据类型
- qform/sform 代码

### 启用 OHIF Viewer（未来计划）

OHIF Viewer 需要 DICOMweb 服务器支持。目前我们正在评估以下方案：

1. **Orthanc** - 轻量级 DICOM 服务器
2. **dcm4chee** - 企业级 PACS 系统
3. **自定义 DICOMweb 代理**

一旦配置完成，将支持：
- 直接在浏览器中查看 DICOM/NIfTI
- MPR（多平面重建）
- 3D 体积渲染
- 窗宽窗位调整

---

## 🧪 测试

运行集成测试脚本：

```bash
uv run python test_nifti_integration.py
```

这将验证：
- ✓ NIfTI 文件出现在目录列表中
- ✓ 元数据端点正常工作
- ✓ 查看器页面可访问
- ✓ 下载功能正常

---

## 📊 文件格式支持

| 格式 | 扩展名 | 支持状态 | 说明 |
|------|--------|---------|------|
| NIfTI-1 | `.nii` | ✅ 基础支持 | 元数据 + 下载 |
| NIfTI-1 (gzip) | `.nii.gz` | ✅ 基础支持 | 元数据 + 下载 |
| DICOM | `.dcm` | ⚠️ 部分支持 | 需要 DICOMweb 服务器 |
| Analyze | `.img/.hdr` | ❌ 不支持 | 建议转换为 NIfTI |

---

## 🔒 安全性

所有 NIfTI 文件访问都经过严格的安全检查：

1. **路径遍历防护** - 确保文件在配置的根目录下
2. **文件类型验证** - 只允许 `.nii` 和 `.nii.gz` 扩展名
3. **超时保护** - 大文件读取有 30 秒超时限制

---

## 🐛 故障排除

### 问题：点击 .nii 文件没有反应

**解决方案：**
1. 检查浏览器是否阻止了弹出窗口
2. 确认文件扩展名是 `.nii` 或 `.nii.gz`
3. 查看浏览器控制台是否有错误

### 问题：元数据显示为 "Unknown"

**解决方案：**
1. 安装 nibabel：`uv pip install nibabel`
2. 重启服务器
3. 刷新页面

### 问题：下载的文件无法打开

**解决方案：**
1. 确认文件完整性（比较文件大小）
2. 尝试用 ITK-SNAP 或 3D Slicer 打开
3. 检查文件是否损坏

---

## 📝 开发计划

### 短期（1-2 个月）

- [ ] 集成 vtk.js 实现浏览器内 2D 切片查看
- [ ] 添加轴向/冠状面/矢状面切换
- [ ] 实现窗宽窗位调整
- [ ] 支持简单的测量工具

### 中期（3-6 个月）

- [ ] 完整的 3D 体积渲染
- [ ] MPR（多平面重建）
- [ ] 图像配准功能
- [ ] 基本的分割工具

### 长期（6+ 个月）

- [ ] OHIF Viewer 完整集成
- [ ] DICOMweb 服务器部署
- [ ] AI 辅助分析工具
- [ ] 协作标注功能

---

## 🎨 VTK.js 3D 查看器功能

### 核心特性

**1. 多平面重建 (MPR)**
- **Axial (轴向)**: 水平切片，从上到下浏览
- **Coronal (冠状面)**: 前后切片，从前到后浏览
- **Sagittal (矢状面)**: 侧面切片，从左到右浏览

**2. 窗宽窗位调整**
- **Window Level (中心)**: 控制图像亮度
- **Window Width (宽度)**: 控制对比度
- 实时预览调整效果

**3. 交互操作**
- **鼠标滚轮**: 缩放
- **左键拖动**: 平移
- **右键拖动**: 旋转（3D 模式）
- **全屏模式**: 沉浸式查看

### 技术架构

```
NIfTI 文件
    ↓
itk-wasm (解析 .nii/.nii.gz)
    ↓
VTK.js ImageData (转换为 VTK 格式)
    ↓
vtkImageSliceMapper (2D 切片映射)
    ↓
vtkImageSlice (渲染 actor)
    ↓
WebGL Renderer (浏览器渲染)
```

### 性能优化

- ✅ 懒加载：仅在需要时加载 VTK.js 库
- ✅ 流式传输：大文件分块读取
- ✅ WebGL 加速：GPU 渲染
- ✅ 内存管理：自动清理未使用的资源

---

欢迎提交 Issue 和 Pull Request！

**报告问题：**
- 描述具体问题
- 提供复现步骤
- 附上相关文件（如果可能）

**功能请求：**
- 说明使用场景
- 描述期望的行为
- 提供参考资料

---

## 📚 相关资源

- [NIfTI 格式规范](https://nifti.nimh.nih.gov/)
- [ITK-SNAP 文档](http://www.itksnap.org/pmwiki/pmwiki.php)
- [3D Slicer 教程](https://slicer.readthedocs.io/)
- [OHIF Viewer](https://ohif.org/)
- [VTK.js](https://kitware.github.io/vtk-js/)

---

## 📄 许可证

本项目遵循 MIT 许可证。

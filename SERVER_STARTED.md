# WSI Viewer 启动成功！

## 🎉 项目已成功启动

WSI Viewer 服务正在运行中！

### 访问地址

- **主界面**: http://localhost:8010
- **健康检查**: http://localhost:8010/health
- **API文档**: http://localhost:8010/docs (FastAPI自动生成的Swagger UI)

### 当前配置

- **数据目录**: `D:/wsi-viewer/data`
- **端口**: 8010
- **主机**: 0.0.0.0
- **缓存**: 已禁用（使用本地LRU缓存）

### 可用文件

在 `data` 目录中发现了以下文件：

**WSI 病理切片文件 (.svs):**
- TCGA-EW-A6S9-01A-02-TS2.C421885C-98C3-45B9-B01B-49779B87922C.svs
- TCGA-OR-A5J1-01A-01-TS1.CFE08710-54B8-45B0-86AE-500D6E36D8A5.svs
- TCGA-OR-A5J1-01Z-00-DX1.600C7D8C-F04C-4125-AF14-B1E76DC01A1E.svs
- TCGA-OR-A5J1-01Z-00-DX2.E113B2B4-E756-4E5F-8C21-8A7E62DC773B.svs
- TCGA-OR-A5J1-01Z-00-DX3.E71E8714-A209-48A4-B381-97E633C9BF7F.svs
- TCGA-OR-A5J1-01Z-00-DX4.5AC3D3FB-B11F-4853-AFC0-70AF976ECAEE.svs
- TCGA-OR-A5J1-01Z-00-DX5.145D832C-4AA8-43F4-A904-BC2C3B02073E.svs

**NIfTI 医学影像文件 (.nii):**
- Brats18_2013_2_1_t1.nii

### 功能特性

#### 病理切片查看 (WSI)
- 🔬 高性能浏览：使用OpenSeadragon实现流畅的平移/缩放
- 📏 智能比例尺：基于切片元数据自动显示µm/mm测量
- 🖼️ 缩略图：快速预览生成
- 📊 元数据显示：查看切片属性、扫描仪信息、分辨率等

#### 医学影像查看 (NIfTI)
- 🧠 3D可视化：使用VTK.js在浏览器中查看NIfTI文件
- 🔄 多平面重建：轴位、冠状位、矢状位视图
- 🎨 窗宽/窗位调整：实时亮度和对比度控制
- 🖱️ 交互式导航：缩放、平移和切片浏览

### 如何使用

1. **打开浏览器**访问 http://localhost:8010
2. **浏览文件**：在左侧文件树中查看可用的切片和影像文件
3. **查看WSI文件**：点击 `.svs` 文件打开病理切片查看器
4. **查看NIfTI文件**：点击 `.nii` 文件打开3D医学影像查看器

### 停止服务

要停止服务器，请在终端中按 `Ctrl+C`

### 其他启动方式

#### 方式1：使用uvicorn（当前方式）
```bash
cd D:\wsi-viewer
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload
```

#### 方式2：使用wsi-viewer命令
```bash
cd D:\wsi-viewer
uv run wsi-viewer D:\wsi-viewer\data --port 8010
```

#### 方式3：使用Python SDK
```python
from wsi_sdk import quick_start
quick_start("D:/wsi-viewer/data")
```

#### 方式4：使用Docker
```bash
docker-compose build
docker-compose up -d
```

### 技术栈

- **后端**: Python 3.13, FastAPI, OpenSlide
- **前端**: Vue.js 3, OpenSeadragon, VTK.js
- **缓存**: Redis (可选), 本地LRU缓存
- **部署**: Docker, Uvicorn

### 需要帮助？

查看详细文档：
- [README.md](README.md) - 完整的项目文档
- [DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md) - Docker快速启动指南
- [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md) - NIfTI集成指南
- [VTK_VIEWER_README.md](VTK_VIEWER_README.md) - VTK.js查看器文档

---

**享受您的WSI浏览体验！** 🎊

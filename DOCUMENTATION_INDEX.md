# 📚 WSI Browser 文档索引

欢迎使用 WSI Browser！本文档索引帮助你快速找到所需信息。

---

## 🚀 新手入门

### 我想快速开始

- **5分钟部署** → [DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md)
- **完整部署指南** → [DEPLOYMENT.md](DEPLOYMENT.md)
- **部署前检查** → [DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md)

### 我想了解项目

- **项目概述** → [README.md](README.md)
- **功能特性** → [README.md#features](README.md#features)
- **技术架构** → [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)

---

## 🔬 病理切片 (WSI)

### 查看幻灯片

- **基本使用** → [README.md#quick-start](README.md#quick-start)
- **支持的格式** → [README.md#whole-slide-images-wsi](README.md#whole-slide-images-wsi)
- **API 端点** → [README.md#api-endpoints](README.md#api-endpoints)

### 性能优化

- **缓存配置** → [README.md#performance-optimization](README.md#performance-optimization)
- **Redis 调优** → [DEPLOYMENT.md#redis-优化](DEPLOYMENT.md#1-redis-优化)
- **NFS 挂载** → [DEPLOYMENT.md#nfs-挂载优化](DEPLOYMENT.md#2-nfs-挂载优化)

---

## 🧠 医学影像 (NIfTI)

### 快速开始

- **VTK.js 查看器介绍** → [VTK_VIEWER_README.md](VTK_VIEWER_README.md)
- **一键测试** → [VTK_VIEWER_TEST_GUIDE.md](VTK_VIEWER_TEST_GUIDE.md)
- **运行测试脚本** → `uv run python test_vtk_viewer.py`

### 功能说明

- **集成指南** → [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md)
- **支持格式** → [NIFTI_INTEGRATION.md#文件格式支持](NIFTI_INTEGRATION.md#-文件格式支持)
- **API 端点** → [NIFTI_INTEGRATION.md#api-端点](NIFTI_INTEGRATION.md#-api-端点)

### 使用桌面应用

- **ITK-SNAP** → [NIFTI_INTEGRATION.md#itk-snap](NIFTI_INTEGRATION.md#itk-snap推荐用于标注)
- **3D Slicer** → [SLICER_INTEGRATION_GUIDE.md](SLICER_INTEGRATION_GUIDE.md) - 完整集成指南（NEW!）

### 技术实现

- **实现总结** → [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
- **数据处理流程** → [IMPLEMENTATION_SUMMARY.md#数据处理流程](IMPLEMENTATION_SUMMARY.md#3-数据处理流程)
- **代码示例** → [IMPLEMENTATION_SUMMARY.md#关键代码片段](IMPLEMENTATION_SUMMARY.md#关键代码片段)

---

## 🐳 Docker 部署

### 快速部署

- **5分钟指南** → [DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md)
- **docker-compose 配置** → [DOCKER_QUICKSTART.md#完整-docker-compose-配置](DOCKER_QUICKSTART.md#-完整-docker-compose-配置)

### 常用操作

- **查看日志** → [DOCKER_QUICKSTART.md#查看日志](DOCKER_QUICKSTART.md#查看日志)
- **重启服务** → [DOCKER_QUICKSTART.md#重启服务](DOCKER_QUICKSTART.md#重启服务)
- **更新应用** → [DOCKER_QUICKSTART.md#更新应用](DOCKER_QUICKSTART.md#更新应用)

### 故障排除

- **容器无法启动** → [DOCKER_QUICKSTART.md#问题-1-容器无法启动](DOCKER_QUICKSTART.md#问题-1-容器无法启动)
- **Redis 连接失败** → [DOCKER_QUICKSTART.md#问题-2-redis-连接失败](DOCKER_QUICKSTART.md#问题-2-redis-连接失败)
- **内存不足** → [DOCKER_QUICKSTART.md#问题-4-内存不足](DOCKER_QUICKSTART.md#问题-4-内存不足)

---

## 🖥️ 本地部署

### Windows

```powershell
# 安装依赖
pip install uv
uv sync

# 启动服务器
.\start.ps1

# 测试 NIfTI 查看器
.\test_vtk_quick.ps1
```

### Linux

```bash
# 安装依赖
pip install uv
uv sync

# 启动 Redis
sudo systemctl start redis

# 启动服务器
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010
```

### macOS

```bash
# 安装依赖
brew install python@3.13 openslide redis
pip install uv
uv sync

# 启动 Redis
brew services start redis

# 启动服务器
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010
```

---

## 🔧 配置参考

### config.yml

- **完整示例** → [config.example.yml](config.example.yml)
- **根目录配置** → [README.md#configyml-reference](README.md#configyml-reference)
- **缓存配置** → [README.md#cache-configuration](README.md#cache-configuration)

### 环境变量

- **变量列表** → [DOCKER_QUICKSTART.md#环境变量参考](DOCKER_QUICKSTART.md#-环境变量参考)
- **Docker 配置** → [DEPLOYMENT.md#环境变量配置](DEPLOYMENT.md#3-环境变量配置)

---

## 📊 API 文档

### WSI 相关

| 端点 | 说明 | 文档 |
|------|------|------|
| `GET /api/tree` | 目录树结构 | [README.md](README.md#api-endpoints) |
| `GET /api/thumb/{id}` | 缩略图 | [README.md](README.md#api-endpoints) |
| `GET /api/meta/{id}` | 元数据 | [README.md](README.md#api-endpoints) |
| `GET /dzi/{id}.dzi` | DZI 描述符 | [README.md](README.md#api-endpoints) |

### NIfTI 相关

| 端点 | 说明 | 文档 |
|------|------|------|
| `GET /nifti-viewer` | VTK.js 查看器 | [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md#api-端点) |
| `GET /api/nifti/file` | 文件二进制数据 | [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md#api-端点) |
| `GET /api/nifti/meta` | 文件元数据 | [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md#api-端点) |
| `GET /api/nifti/download` | 文件下载 | [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md#api-端点) |

### 系统相关

| 端点 | 说明 | 文档 |
|------|------|------|
| `GET /health` | 健康检查 | [README.md](README.md#api-endpoints) |

---

## 🐛 故障排除

### 常见问题

- **幻灯片不显示** → [DEPLOYMENT.md#问题-1-幻灯片不显示](DEPLOYMENT.md#问题-1-幻灯片不显示)
- **性能缓慢** → [DEPLOYMENT.md#问题-4-性能缓慢](DEPLOYMENT.md#问题-4-性能缓慢)
- **NIfTI 加载失败** → [DEPLOYMENT.md#问题-3-nifti-查看器加载失败](DEPLOYMENT.md#问题-3-nifti-查看器加载失败)

### Docker 问题

- **容器启动失败** → [DOCKER_QUICKSTART.md#问题-1-容器无法启动](DOCKER_QUICKSTART.md#问题-1-容器无法启动)
- **网络连接问题** → [DOCKER_QUICKSTART.md#问题-2-redis-连接失败](DOCKER_QUICKSTART.md#问题-2-redis-连接失败)

### NIfTI 问题

- **页面卡在加载** → [VTK_VIEWER_TEST_GUIDE.md#问题-1-页面一直显示-loading](VTK_VIEWER_TEST_GUIDE.md#问题-1-页面一直显示-loading)
- **图像显示黑色** → [VTK_VIEWER_TEST_GUIDE.md#问题-3-图像显示为黑色](VTK_VIEWER_TEST_GUIDE.md#问题-3-图像显示为黑色)
- **加载速度慢** → [VTK_VIEWER_TEST_GUIDE.md#问题-4-切片切换很慢](VTK_VIEWER_TEST_GUIDE.md#问题-4-切片切换很慢)

---

## 🔒 安全

### 最佳实践

- **访问控制** → [DEPLOYMENT.md#1-访问控制](DEPLOYMENT.md#1-访问控制)
- **SSL/TLS** → [DEPLOYMENT.md#2-ssltls-配置](DEPLOYMENT.md#2-ssltls-配置)
- **防火墙** → [DEPLOYMENT.md#3-防火墙配置](DEPLOYMENT.md#3-防火墙配置)
- **文件权限** → [DEPLOYMENT.md#4-文件权限](DEPLOYMENT.md#4-文件权限)

### Docker 安全

- **限制 Redis 访问** → [DOCKER_QUICKSTART.md#1-限制-redis-访问](DOCKER_QUICKSTART.md#1-限制-redis-访问)
- **启用 HTTPS** → [DOCKER_QUICKSTART.md#2-启用-https](DOCKER_QUICKSTART.md#2-启用-https)
- **添加认证** → [DOCKER_QUICKSTART.md#3-添加基本认证](DOCKER_QUICKSTART.md#3-添加基本认证)

---

## 📈 监控和维护

### 健康检查

```bash
curl http://localhost:8010/health
```

### 日志管理

- **查看日志** → [DOCKER_QUICKSTART.md#查看日志](DOCKER_QUICKSTART.md#查看日志)
- **日志轮转** → [DEPLOYMENT.md#2-日志管理](DEPLOYMENT.md#2-日志管理)

### 备份策略

- **自动备份脚本** → [DEPLOYMENT.md#4-备份策略](DEPLOYMENT.md#4-备份策略)
- **Redis 备份** → [DOCKER_QUICKSTART.md#备份数据](DOCKER_QUICKSTART.md#备份数据)

### 性能监控

- **资源监控** → [DOCKER_QUICKSTART.md#资源监控](DOCKER_QUICKSTART.md#资源监控)
- **Prometheus + Grafana** → [DEPLOYMENT.md#3-性能监控](DEPLOYMENT.md#3-性能监控)

---

## 🎓 学习资源

### VTK.js

- [官方文档](https://kitware.github.io/vtk-js/)
- [示例库](https://kitware.github.io/vtk-js/examples/)
- [API 参考](https://kitware.github.io/vtk-js/api/)

### ITK-WASM

- [项目主页](https://insightsoftwareconsortium.github.io/ITK-Wasm/)
- [NIfTI 支持](https://insightsoftwareconsortium.github.io/ITK-Wasm/docs/javascript/nifti.html)

### OpenSlide

- [官方网站](https://openslide.org/)
- [Python API](https://openslide.org/api/python/)
- [支持格式](https://openslide.org/formats/)

### 医学影像

- [NIfTI 格式规范](https://nifti.nimh.nih.gov/)
- [DICOM 标准](https://www.dicomstandard.org/)
- [ITK-SNAP 文档](http://www.itksnap.org/pmwiki/pmwiki.php)
- [3D Slicer 教程](https://slicer.readthedocs.io/)

---

## 🤝 贡献

### 开发指南

- **项目结构** → [README.md#project-structure](README.md#project-structure)
- **添加功能** → [README.md#adding-features](README.md#adding-features)
- **测试和代码检查** → [README.md#tests--linting](README.md#tests--linting)

### 提交 Issue

- **报告 Bug** → 提供复现步骤、日志、配置
- **功能请求** → 说明使用场景、期望行为
- **GitHub Issues** → https://github.com/KatherLab/wsi-browser/issues

---

## 📋 快速查找

### 按主题

| 主题 | 文档 |
|------|------|
| 快速开始 | [DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md) |
| 完整部署 | [DEPLOYMENT.md](DEPLOYMENT.md) |
| 部署检查 | [DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md) |
| NIfTI 支持 | [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md) |
| VTK.js 查看器 | [VTK_VIEWER_README.md](VTK_VIEWER_README.md) |
| 测试指南 | [VTK_VIEWER_TEST_GUIDE.md](VTK_VIEWER_TEST_GUIDE.md) |
| 技术实现 | [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md) |
| API 文档 | [README.md#api-endpoints](README.md#api-endpoints) |
| 配置参考 | [README.md#configuration](README.md#configuration) |
| 故障排除 | [DEPLOYMENT.md#故障排除](DEPLOYMENT.md#故障排除) |

### 按文件格式

| 格式 | 文档 |
|------|------|
| .svs, .tif (WSI) | [README.md#whole-slide-images-wsi](README.md#whole-slide-images-wsi) |
| .nii, .nii.gz (NIfTI) | [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md) |
| .dcm (DICOM) | [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md) |

### 按部署方式

| 方式 | 文档 |
|------|------|
| Docker Compose | [DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md) |
| 本地运行 | [DEPLOYMENT.md#本地部署](DEPLOYMENT.md#本地部署) |
| 生产环境 | [DEPLOYMENT.md#生产环境部署](DEPLOYMENT.md#生产环境部署) |
| Kubernetes | [DEPLOYMENT.md#kubernetes](DEPLOYMENT.md#kubernetes) |

---

## 🆘 获取帮助

### 文档

- 首先查阅相关文档（见上方链接）
- 使用搜索功能查找关键词

### 社区

- **GitHub Issues:** https://github.com/KatherLab/wsi-browser/issues
- **Discussions:** https://github.com/KatherLab/wsi-browser/discussions

### 紧急支持

- 运维团队: ops@example.com
- 技术支持: support@example.com

---

## 📝 文档更新记录

| 日期 | 版本 | 更新内容 |
|------|------|---------|
| 2026-05-01 | v2.0 | 添加 NIfTI 支持和 VTK.js 查看器文档 |
| 2026-05-01 | v2.0 | 创建完整部署指南和检查清单 |
| 2026-05-01 | v2.0 | 添加 Docker 快速部署指南 |
| 2026-05-01 | v2.0 | 创建文档索引 |

---

**文档索引版本:** v1.0  
**最后更新:** 2026-05-01

💡 **提示:** 使用浏览器搜索功能 (Ctrl+F) 快速查找关键词！

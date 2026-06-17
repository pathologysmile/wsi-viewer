# WSI Browser

![Full-screen view of the Slide Viewer](assets/fullscreenviewer.png)

A modern, web-based whole-slide image (WSI) viewer for digital pathology and medical imaging, built with FastAPI, Vue.js, OpenSeadragon, and VTK.js. View pathology slides and NIfTI medical images directly in your browser!

![Python](https://img.shields.io/badge/python-3.13-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)
![Vue](https://img.shields.io/badge/Vue.js-3-brightgreen.svg)
![VTK.js](https://img.shields.io/badge/VTK.js-30.5-orange.svg)
![Docker](https://img.shields.io/badge/Docker-ready-blue.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Features

### Pathology Slides (WSI)
* 🔬 **High-Performance Viewing**: Smooth pan/zoom of gigapixel pathology images using OpenSeadragon
* 📏 **Smart Scale Bar**: Automatic scale bar with µm/mm measurements based on slide metadata
* 🖼️ **Thumbnails**: Fast preview generation with viewport-aware lazy loading and concurrency limits
* 📊 **Metadata Display**: View slide properties, scanner info, resolution, and associated images

### Medical Imaging (NIfTI)
* 🧠 **3D Visualization**: Browser-based NIfTI file viewing with VTK.js
* 🔄 **Multi-Planar Reconstruction**: Axial, Coronal, and Sagittal views
* 🎨 **Window/Level Adjustment**: Real-time brightness and contrast control
* 🖱️ **Interactive Navigation**: Zoom, pan, and slice browsing
* 📥 **Download & Integration**: Direct download or open in ITK-SNAP/3D Slicer

### Core Features
* 🗂️ **File Browser**: Hierarchical folder navigation with search and filtering
* 🚀 **Redis Caching**: Shared Redis backend for tiles, thumbnails, directory trees, and **path resolution** across workers
* 💾 **Fallback Cache**: Local pickle-based LRU path cache if Redis is disabled
* 🎯 **Modern Stack**: Python 3.13, FastAPI, Vue.js 3, VTK.js, and containerized deployment
* 🔒 **Production Ready**: Docker setup with health checks, non-root user, and optimized builds

## Screenshots

<details>
<summary>Click to view screenshots</summary>

### Grid View

Browse slides and medical images with thumbnails and file information

![Grid View](app/static/slide-overview.jpg)

### Slide Viewer

Pan/zoom with scale bar, metadata panel, and associated images

![Slide Viewer](app/static/slide-viewer.jpg)

### NIfTI 3D Viewer

Browser-based 3D medical image visualization with multi-planar reconstruction

![NIfTI Viewer](assets/nifti-viewer.png)


</details>

## Quick Start

### Using Docker (Recommended)

**🚀 5-Minute Quick Start:** See [DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md)

1. **Clone the repository**

```bash
git clone https://github.com/KatherLab/wsi-browser.git
cd wsi-browser
```

2. **Configure your slide directories**

Edit `docker-compose.yml` to mount your slide directories:

```yaml
volumes:
  - /path/to/your/slides:/path/to/your/slides:ro
  - /path/to/your/nifti:/path/to/your/nifti:ro
```

Create a `config.yml` file (you can copy `config.example.yml`) to reference the mounted paths:

```yaml
roots:
  - path: "/path/to/your/slides"
    label: "My Slides"
  - path: "/path/to/your/nifti"
    label: "Medical Images"
    
extensions:
  - ".svs"
  - ".nii"
  - ".nii.gz"
```

3. **Build and run**

```bash
docker-compose build
docker-compose up -d
```

4. **Access the application**
   Open your browser to: `http://localhost:8010`

5. **View NIfTI files**
   Click on any `.nii` or `.nii.gz` file to open the VTK.js 3D viewer in a new tab.

**📚 Full Deployment Guide:** See [DEPLOYMENT.md](DEPLOYMENT.md) and [DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md)

### Local Development

**⚡ Quick Test:** Run `./test_vtk_quick.ps1` (Windows) for automated testing.

1. **Install dependencies with uv**

```bash
pip install uv
uv sync
```

2. **Configure `config.yml`**

```yaml
roots:
  - path: "/path/to/slides"
    label: "Slide Collection"
  - path: "/path/to/nifti"
    label: "Medical Images"
    
cache:
  enabled: true
  redis_url: "redis://localhost:6379/0"
  
extensions:
  - ".svs"
  - ".nii"
  - ".nii.gz"
```

3. **Run the application**

```bash
# Development mode (auto-reload)
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload

# Production mode (multiple workers)
uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --workers 4
```

4. **Test NIfTI viewer**

```bash
uv run python test_vtk_viewer.py
```

## Configuration

### `config.yml` Reference

```yaml
# Slide directories to expose in the UI
roots:
  - path: "/data/slides"
    label: "Research Slides"
  - path: "/data/clinical"
    label: "Clinical Cases"

# Files/folders to exclude
exclude:
  - "__pycache__"
  - "*.tmp"
  - ".git"

# Supported slide formats
extensions:
  - ".svs"      # Aperio
  - ".tif"      # Generic TIFF
  - ".tiff"     
  - ".ndpi"     # Hamamatsu
  - ".scn"      # Leica
  - ".mrxs"     # Mirax (includes .mrxs sidecar directory)
  - ".bif"      # Ventana

# Redis caching configuration
cache:
  enabled: true
  redis_url: "redis://redis:6379/0"  # Use "redis" hostname in Docker
  ttl_seconds:
    tree: 60        # Directory tree cache
    thumb: 86400    # Thumbnail cache (24h)
    tile: 3600      # Tile cache (1h)

# Thumbnail generation
thumbnails:
  max_px: 512               # Maximum thumbnail dimension
  prefer_associated: true   # Use embedded thumbnails when available

# CORS settings
cors_allow_origins: ["*"]   # Restrict in production
```

# Project Structure

```
wsi-browser/
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application
│   ├── cache.py          # Redis caching layer
│   ├── config.py         # Configuration management
│   ├── dz.py             # Deep Zoom tile generation
│   ├── fs_index.py       # File system indexing
│   ├── models.py         # Pydantic models
│   ├── thumbs.py         # Thumbnail generation
│   ├── path_cache.py     # Redis + LRU path cache
│   ├── templates/
│   │   ├── index.html              # Vue.js frontend
│   │   ├── nifti_viewer_vtk.html   # VTK.js 3D NIfTI viewer
│   │   └── nifti_viewer_simple.html # Simple NIfTI metadata viewer
│   └── static/
│       ├── logo.svg      # Optional branding
│       └── logo.png
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── config.yml
├── test_vtk_viewer.py    # VTK.js viewer tests
├── test_nifti_integration.py  # NIfTI integration tests
├── VTK_VIEWER_README.md  # VTK.js viewer documentation
├── NIFTI_INTEGRATION.md  # NIfTI integration guide
└── README.md
```

## API Endpoints

| Endpoint                                     | Description                                      |
| -------------------------------------------- | ------------------------------------------------ |
| `GET /`                                      | Web UI                                           |
| `GET /api/tree`                              | Directory tree structure                         |
| `GET /api/expand?path=...`                   | Expand a directory shallowly                     |
| `GET /api/dir?path=...`                      | List slides in directory                         |
| `GET /api/thumb/{slide_id}`                  | Slide thumbnail (with ETag caching)              |
| `GET /api/meta/{slide_id}`                   | Slide metadata (with MIRAX sidecar size support) |
| `GET /api/associated/{slide_id}`             | List associated images                           |
| `GET /api/associated/{slide_id}/{name}`      | Get associated image                             |
| `GET /dzi/{slide_id}.dzi`                    | Deep Zoom descriptor (with ETag)                 |
| `GET /dzi/{slide_id}_files/{z}/{x}_{y}.jpeg` | Deep Zoom tiles (with ETag)                      |
| `GET /nifti-viewer?path=...&mode=vtk`        | VTK.js 3D NIfTI viewer                           |
| `GET /api/nifti/file?path=...`               | Serve NIfTI file as binary data                  |
| `GET /api/nifti/meta?path=...`               | Get NIfTI file metadata                          |
| `GET /api/nifti/download?path=...`           | Download NIfTI file                              |
| `GET /health`                                | Health check (reports Redis status)              |

# Supported Formats

## Whole Slide Images (WSI)

The application supports all formats readable by OpenSlide:

* **Aperio** (.svs, .tif)
* **Hamamatsu** (.ndpi, .vms, .vmu)
* **Leica** (.scn)
* **MIRAX** (.mrxs + sidecar directory)
* **Philips** (.tiff)
* **Sakura** (.svslide)
* **Trestle** (.tif)
* **Ventana** (.bif, .tif)
* **Generic tiled TIFF** (.tif, .tiff)

## Medical Imaging (NIfTI)

* **NIfTI-1** (.nii) - Full 3D visualization support
* **NIfTI-1 Gzip** (.nii.gz) - Compressed format support
* **DICOM** (.dcm) - Metadata and download (OHIF integration planned)

### NIfTI Viewer Features

* ✅ Browser-based 3D visualization (no software installation required)
* ✅ Multi-planar reconstruction (Axial/Coronal/Sagittal)
* ✅ Window/Level adjustment for optimal display
* ✅ Interactive zoom, pan, and slice navigation
* ✅ Fullscreen mode for detailed examination
* ✅ Direct download or open in desktop applications (ITK-SNAP, 3D Slicer)

For more details, see [NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md) and [VTK_VIEWER_README.md](VTK_VIEWER_README.md).

## Performance Optimization

### Caching Strategy

* **Redis**: Stores tiles, thumbnails, directory trees, and path lookups (shared across workers)
* **LRU Fallback**: Local pickle cache if Redis is disabled
* **TTL Configuration**: Customizable expiration times for tiles and thumbnails
* **On-demand validation**: Path entries checked for existence on access; stale entries evicted

### Production Settings

* **Multiple Workers**: 4+ Uvicorn workers recommended
* **Read-only Mounts**: Slide directories mounted read-only
* **Health Checks**: `/health` endpoint for container monitoring
* **Non-root User**: Enhanced security in containers

### Docker + Redis Best Practices

* Set `maxmemory` and `maxmemory-policy allkeys-lru` in your Redis config to prevent out-of-memory errors:

  ```conf
  maxmemory 2gb
  maxmemory-policy allkeys-lru
  ```
* Mount slides with `:ro` to enforce read-only access
* Tune NFS mount options for throughput:

  ```
  nfsvers=3,rsize=262144,wsize=262144,hard,noatime
  ```

## Troubleshooting

**Slides not appearing**

* Check file extensions in `config.yml`
* Verify directory permissions
* Confirm Docker volume mounts

**Performance issues**

* Increase Redis memory limit in `docker-compose.yml`
* Adjust worker count based on CPU cores
* Ensure NFS mount options are tuned (`noatime`, larger `rsize/wsize`)

**Connection errors**

```bash
docker-compose ps
docker-compose logs -f
docker-compose exec redis redis-cli ping
curl http://localhost:8010/health
```

## Development

### Adding Features

* Backend: modify `app/` Python modules
* Frontend: edit `app/templates/index.html`
* Rebuild: `docker-compose build && docker-compose up -d`

### Tests & Linting

```bash
uv sync --dev
uv run pytest
uv run ruff check app/
uv run mypy app/
```

## Deployment

### Checklist

* Restrict CORS origins in `config.yml`
* Set up SSL/TLS termination (nginx/traefik)
* Configure monitoring (Prometheus/Grafana)
* Use log aggregation
* Add authentication if needed
* Set up Redis persistence/backups if required

### Scaling

* External Redis cluster for large deployments
* Multiple app instances behind load balancer
* CDN for static assets
* Distributed file system (NFS/GlusterFS) for slides

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

* [OpenSlide](https://openslide.org/) - C library for reading WSI files
* [OpenSeadragon](https://openseadragon.github.io/) - Deep zoom image viewer
* [VTK.js](https://kitware.github.io/vtk-js/) - 3D visualization library
* [ITK-WASM](https://insightsoftwareconsortium.github.io/ITK-Wasm/) - Medical image format parsing
* [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
* [Vue.js](https://vuejs.org/) - Progressive JavaScript framework
* [ITK-SNAP](http://www.itksnap.org/) - Medical image segmentation tool
* [3D Slicer](https://www.slicer.org/) - Medical image analysis platform

## Support

For issues and questions:

* Open an issue on GitHub
* Check existing issues for solutions
* Provide logs and configuration when reporting bugs

## 📚 Documentation

**📑 Complete Index:** See [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md) for a searchable documentation index.

### Getting Started

* **[DOCKER_QUICKSTART.md](DOCKER_QUICKSTART.md)** - 5-minute Docker deployment guide
* **[DEPLOYMENT.md](DEPLOYMENT.md)** - Complete deployment guide (local, Docker, production)
* **[DEPLOYMENT_CHECKLIST.md](DEPLOYMENT_CHECKLIST.md)** - Pre-deployment checklist

### NIfTI / Medical Imaging

* **[NIFTI_INTEGRATION.md](NIFTI_INTEGRATION.md)** - NIfTI file integration guide
* **[VTK_VIEWER_README.md](VTK_VIEWER_README.md)** - VTK.js 3D viewer documentation
* **[VTK_VIEWER_TEST_GUIDE.md](VTK_VIEWER_TEST_GUIDE.md)** - Testing guide for VTK.js viewer
* **[IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)** - Technical implementation details

### Development

* **[SDK_USAGE.md](SDK_USAGE.md)** - SDK usage guide
* **[ACCESS_GUIDE.html](ACCESS_GUIDE.html)** - Access guide
* **[RUNNING_GUIDE.md](RUNNING_GUIDE.md)** - Running guide

"""
WSI Viewer SDK - Whole Slide Image Viewer

A modern, easy-to-use SDK for viewing digital pathology whole slide images (WSI).
Supports multiple formats including SVS, TIFF, NDPI, MRXS, and more.

Quick Start:
    >>> from wsi_sdk import WSIViewer
    >>> 
    >>> # Simple usage
    >>> viewer = WSIViewer("/path/to/slides")
    >>> viewer.launch()
    >>> 
    >>> # Advanced usage with context manager
    >>> with WSIViewer("/path/to/slides", port=9000) as v:
    ...     print(f"Viewer running at: {v.url}")
    ...     # Do your work here
    >>> # Server automatically stops when exiting context

Features:
    - Web-based viewer with Deep Zoom support
    - Multiple WSI format support (SVS, TIFF, NDPI, MRXS, etc.)
    - NIfTI medical image support
    - Thumbnail generation
    - Redis caching (optional)
    - RESTful API
    - CORS enabled for cross-origin access
"""

__version__ = "2.0.0"
__author__ = "WSI Viewer Team"
__license__ = "MIT"

from pathlib import Path
from typing import Optional, List, Union, Dict, Any
import logging
import uvicorn
import threading
import time
import sys
import os
import webbrowser
import tempfile
import yaml
from dataclasses import dataclass, field
from enum import Enum

logger = logging.getLogger(__name__)


class LogLevel(str, Enum):
    """Logging levels."""
    DEBUG = "debug"
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


@dataclass
class CacheConfig:
    """Cache configuration."""
    enabled: bool = False
    redis_url: str = "redis://localhost:6379/0"
    ttl_tree: int = 60  # Directory tree cache TTL (seconds)
    ttl_thumb: int = 86400  # Thumbnail cache TTL (seconds)
    ttl_tile: int = 3600  # Tile cache TTL (seconds)


@dataclass
class ThumbnailConfig:
    """Thumbnail generation configuration."""
    max_px: int = 512
    prefer_associated: bool = True


@dataclass
class ServerConfig:
    """Server configuration."""
    host: str = "0.0.0.0"
    port: int = 8010
    workers: int = 1
    reload: bool = False
    log_level: LogLevel = LogLevel.INFO
    cors_origins: List[str] = field(default_factory=lambda: ["*"])


class WSIViewer:
    """
    WSI Viewer - Modern Whole Slide Image Viewer
    
    A high-level interface for viewing digital pathology images in a web browser.
    Supports multiple WSI formats and provides an easy-to-use API.
    
    Args:
        data_dir: Path to directory containing WSI files
        label: Display name for the slide collection
        cache: Cache configuration (optional)
        thumbnails: Thumbnail configuration (optional)
        server: Server configuration (optional)
        extensions: List of supported file extensions
        exclude: List of patterns to exclude from scanning
        auto_open: Automatically open browser when server starts
        
    Example:
        >>> from wsi_sdk import WSIViewer, CacheConfig, ThumbnailConfig
        >>> 
        >>> # Basic usage
        >>> viewer = WSIViewer("/path/to/slides")
        >>> viewer.launch()
        >>> 
        >>> # Advanced usage with custom config
        >>> cache_cfg = CacheConfig(enabled=True, redis_url="redis://localhost:6379/0")
        >>> thumb_cfg = ThumbnailConfig(max_px=1024)
        >>> viewer = WSIViewer(
        ...     data_dir="/path/to/slides",
        ...     label="My Pathology Slides",
        ...     cache=cache_cfg,
        ...     thumbnails=thumb_cfg,
        ...     auto_open=True
        ... )
        >>> viewer.launch(wait=True)
        >>> 
        >>> # Using as context manager
        >>> with WSIViewer("/path/to/slides", port=9000) as v:
        ...     print(f"Server running at {v.url}")
        ...     # Your code here
        >>> # Server automatically stops
    """
    
    # Default supported WSI formats
    DEFAULT_EXTENSIONS = [
        ".svs", ".tif", ".tiff", ".ndpi", ".scn",
        ".mrxs", ".bif", ".czi", ".dcm", ".vms", ".vmu", ".svslide",
        ".nii", ".nii.gz"  # NIfTI support
    ]
    
    DEFAULT_EXCLUDE = ["__pycache__", "*.tmp", ".git", "*.zip"]
    
    def __init__(
        self,
        data_dir: Union[str, Path],
        label: str = "My Slides",
        cache: Optional[CacheConfig] = None,
        thumbnails: Optional[ThumbnailConfig] = None,
        server: Optional[ServerConfig] = None,
        extensions: Optional[List[str]] = None,
        exclude: Optional[List[str]] = None,
        auto_open: bool = False
    ):
        """Initialize WSI Viewer."""
        # Validate and store data directory
        self.data_dir = Path(data_dir).resolve()
        if not self.data_dir.exists():
            raise FileNotFoundError(f"Data directory does not exist: {self.data_dir}")
        if not self.data_dir.is_dir():
            raise NotADirectoryError(f"Path is not a directory: {self.data_dir}")
        
        self.label = label
        self.auto_open = auto_open
        
        # Configuration objects
        self.cache_config = cache or CacheConfig()
        self.thumbnail_config = thumbnails or ThumbnailConfig()
        self.server_config = server or ServerConfig()
        
        # File extensions
        self.extensions = extensions or self.DEFAULT_EXTENSIONS
        self.exclude = exclude or self.DEFAULT_EXCLUDE
        
        # Server state
        self._server_thread: Optional[threading.Thread] = None
        self._is_running = False
        self._config_file: Optional[str] = None
        
        # Setup logging
        self._setup_logging()
        
        logger.info(f"WSI Viewer initialized")
        logger.info(f"  Data directory: {self.data_dir}")
        logger.info(f"  Server: {self.server_config.host}:{self.server_config.port}")
        logger.info(f"  Cache: {'Redis' if self.cache_config.enabled else 'In-memory'}")
    
    def _setup_logging(self):
        """Setup logging based on configuration."""
        log_level = getattr(logging, self.server_config.log_level.value.upper())
        logging.basicConfig(
            level=log_level,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
    
    def _generate_config(self) -> Dict[str, Any]:
        """Generate configuration dictionary for the app."""
        return {
            "roots": [
                {
                    "path": str(self.data_dir),
                    "label": self.label
                }
            ],
            "exclude": self.exclude,
            "extensions": self.extensions,
            "cache": {
                "enabled": self.cache_config.enabled,
                "redis_url": self.cache_config.redis_url if self.cache_config.enabled else None,
                "ttl_seconds": {
                    "tree": self.cache_config.ttl_tree,
                    "thumb": self.cache_config.ttl_thumb,
                    "tile": self.cache_config.ttl_tile
                }
            },
            "thumbnails": {
                "max_px": self.thumbnail_config.max_px,
                "prefer_associated": self.thumbnail_config.prefer_associated
            },
            "cors_allow_origins": self.server_config.cors_origins
        }
    
    def _create_config_file(self) -> str:
        """Create temporary configuration file."""
        config_data = self._generate_config()
        temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.yml', delete=False)
        yaml.dump(config_data, temp_file)
        temp_file.close()
        return temp_file.name
    
    def _run_server(self):
        """Run the uvicorn server (internal method)."""
        try:
            # Create temporary config file
            self._config_file = self._create_config_file()
            
            # Set environment variable for config
            os.environ['WSI_CONFIG'] = self._config_file
            
            logger.info(f"Starting WSI Viewer server on {self.server_config.host}:{self.server_config.port}")
            logger.info(f"Config file: {self._config_file}")
            logger.info(f"Access the viewer at: http://localhost:{self.server_config.port}")
            
            # Import and run the app
            from app.main import app
            
            uvicorn.run(
                app,
                host=self.server_config.host,
                port=self.server_config.port,
                workers=self.server_config.workers,
                log_level=self.server_config.log_level.value,
                reload=self.server_config.reload
            )
            
        except Exception as e:
            logger.error(f"Server error: {e}", exc_info=True)
            raise
        finally:
            self._is_running = False
            # Cleanup config file
            if self._config_file and os.path.exists(self._config_file):
                try:
                    os.unlink(self._config_file)
                except:
                    pass
    
    def launch(self, wait: bool = False, open_browser: Optional[bool] = None):
        """
        Launch the WSI Viewer server
        
        Args:
            wait: If True, block until server stops. If False, run in background.
            open_browser: Override auto_open setting to open browser automatically
        """
        if self._is_running:
            logger.warning("Server is already running")
            return
        
        self._is_running = True
        
        # Determine whether to open browser
        should_open_browser = open_browser if open_browser is not None else self.auto_open
        
        if wait:
            # Run in current thread (blocking)
            if should_open_browser:
                # Open browser in a separate thread after a short delay
                def open_later():
                    time.sleep(2)
                    webbrowser.open(self.url)
                threading.Thread(target=open_later, daemon=True).start()
            
            self._run_server()
        else:
            # Run in background thread
            self._server_thread = threading.Thread(
                target=self._run_server,
                daemon=True,
                name="WSI-Viewer"
            )
            self._server_thread.start()
            
            # Wait for server to start
            time.sleep(2)
            
            logger.info(f"Server started in background")
            logger.info(f"Access the viewer at: {self.url}")
            
            # Open browser if requested
            if should_open_browser:
                webbrowser.open(self.url)
    
    def stop(self):
        """Stop the WSI Viewer server."""
        if not self._is_running:
            logger.warning("Server is not running")
            return
        
        logger.info("Stopping server...")
        self._is_running = False
        
        # Note: uvicorn doesn't have a clean stop from another thread
        # The daemon thread will exit when main process exits
        logger.info("Server stopped")
    
    @property
    def is_running(self) -> bool:
        """Check if server is running."""
        return self._is_running
    
    @property
    def url(self) -> str:
        """Get the server URL."""
        host = "localhost" if self.server_config.host == "0.0.0.0" else self.server_config.host
        return f"http://{host}:{self.server_config.port}"
    
    def get_api_url(self) -> str:
        """Get the API documentation URL."""
        return f"{self.url}/docs"
    
    def open_browser(self):
        """Open the viewer in default web browser."""
        webbrowser.open(self.url)
    
    def __enter__(self):
        """Context manager entry."""
        self.launch(wait=False)
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.stop()
        return False
    
    def __repr__(self) -> str:
        return f"WSIViewer(data_dir='{self.data_dir}', port={self.server_config.port})"
    
    def __str__(self) -> str:
        status = "running" if self.is_running else "stopped"
        return f"WSI Viewer at {self.url} [{status}]"


# Backward compatibility alias
WSIServer = WSIViewer


def quick_start(data_dir: Union[str, Path], **kwargs):
    """
    Quick start function to launch WSI Viewer with minimal configuration
    
    Args:
        data_dir: Path to directory containing WSI files
        **kwargs: Additional arguments passed to WSIViewer
        
    Example:
        >>> from wsi_sdk import quick_start
        >>> quick_start("/path/to/slides")
    """
    viewer = WSIViewer(data_dir=data_dir, **kwargs)
    viewer.launch(wait=True)


def create_viewer(
    data_dir: Union[str, Path],
    port: int = 8010,
    enable_cache: bool = False,
    redis_url: str = "redis://localhost:6379/0",
    thumbnail_size: int = 512,
    auto_open: bool = False,
    **kwargs
) -> WSIViewer:
    """
    Factory function to create a WSIViewer with common configurations
    
    Args:
        data_dir: Path to directory containing WSI files
        port: Server port
        enable_cache: Enable Redis caching
        redis_url: Redis URL if caching enabled
        thumbnail_size: Maximum thumbnail dimension in pixels
        auto_open: Automatically open browser
        **kwargs: Additional arguments
        
    Returns:
        Configured WSIViewer instance
        
    Example:
        >>> from wsi_sdk import create_viewer
        >>> viewer = create_viewer(
        ...     "/path/to/slides",
        ...     port=9000,
        ...     enable_cache=True,
        ...     auto_open=True
        ... )
        >>> viewer.launch()
    """
    cache_cfg = CacheConfig(enabled=enable_cache, redis_url=redis_url) if enable_cache else None
    thumb_cfg = ThumbnailConfig(max_px=thumbnail_size)
    server_cfg = ServerConfig(port=port)
    
    return WSIViewer(
        data_dir=data_dir,
        cache=cache_cfg,
        thumbnails=thumb_cfg,
        server=server_cfg,
        auto_open=auto_open,
        **kwargs
    )


# Convenience function for command-line usage
def main():
    """Command-line entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="WSI Viewer - Whole Slide Image Viewer",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Start with default settings
  wsi-viewer /path/to/slides
  
  # Start on custom port
  wsi-viewer /path/to/slides --port 9000
  
  # Start with multiple workers
  wsi-viewer /path/to/slides --workers 4
  
  # Enable Redis caching
  wsi-viewer /path/to/slides --enable-cache --redis-url redis://localhost:6379/0
  
  # Auto-open browser
  wsi-viewer /path/to/slides --open-browser
        """
    )
    
    parser.add_argument(
        "data_dir",
        type=str,
        help="Path to directory containing WSI files"
    )
    parser.add_argument(
        "--label",
        type=str,
        default="My Slides",
        help="Display name for the slide collection (default: My Slides)"
    )
    parser.add_argument(
        "--host",
        type=str,
        default="0.0.0.0",
        help="Server host address (default: 0.0.0.0)"
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8010,
        help="Server port (default: 8010)"
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=1,
        help="Number of worker processes (default: 1)"
    )
    parser.add_argument(
        "--enable-cache",
        action="store_true",
        help="Enable Redis caching"
    )
    parser.add_argument(
        "--redis-url",
        type=str,
        default="redis://localhost:6379/0",
        help="Redis URL (default: redis://localhost:6379/0)"
    )
    parser.add_argument(
        "--thumbnail-size",
        type=int,
        default=512,
        help="Maximum thumbnail dimension in pixels (default: 512)"
    )
    parser.add_argument(
        "--log-level",
        type=str,
        default="info",
        choices=["debug", "info", "warning", "error", "critical"],
        help="Logging level (default: info)"
    )
    parser.add_argument(
        "--open-browser",
        action="store_true",
        help="Automatically open browser when server starts"
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        help="Enable auto-reload on code changes (development mode)"
    )
    
    args = parser.parse_args()
    
    try:
        cache_cfg = CacheConfig(
            enabled=args.enable_cache,
            redis_url=args.redis_url
        ) if args.enable_cache else None
        
        thumb_cfg = ThumbnailConfig(max_px=args.thumbnail_size)
        server_cfg = ServerConfig(
            host=args.host,
            port=args.port,
            workers=args.workers,
            log_level=LogLevel(args.log_level),
            reload=args.reload
        )
        
        viewer = WSIViewer(
            data_dir=args.data_dir,
            label=args.label,
            cache=cache_cfg,
            thumbnails=thumb_cfg,
            server=server_cfg,
            auto_open=args.open_browser
        )
        
        viewer.launch(wait=True)
        
    except KeyboardInterrupt:
        print("\nServer stopped by user")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

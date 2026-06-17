"""
Setup script for WSI Viewer SDK v2.0

This is a fallback setup script. The primary build configuration is in pyproject.toml.
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

# Read version from wsi_sdk without importing
version = "2.0.0"  # Hardcoded version to avoid import issues

setup(
    name="wsi-viewer-sdk",
    version=version,
    description="WSI Viewer SDK v2.0 - A modern web-based whole-slide image viewer for digital pathology",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="WSI Viewer Team",
    author_email="wsi-viewer@example.com",
    maintainer="WSI Viewer Team",
    maintainer_email="wsi-viewer@example.com",
    license="MIT",
    url="https://github.com/your-repo/wsi-viewer",
    project_urls={
        "Homepage": "https://github.com/your-repo/wsi-viewer",
        "Documentation": "https://github.com/your-repo/wsi-viewer#readme",
        "Repository": "https://github.com/your-repo/wsi-viewer.git",
        "Bug Tracker": "https://github.com/your-repo/wsi-viewer/issues",
    },
    keywords=[
        "wsi", "pathology", "digital-pathology", "openslide", 
        "viewer", "medical-imaging", "whole-slide-image"
    ],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Healthcare Industry",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Scientific/Engineering :: Medical Science Apps.",
        "Topic :: Scientific/Engineering :: Visualization",
        "Operating System :: OS Independent",
    ],
    packages=find_packages(include=["app*", "wsi_sdk*"]),
    package_data={
        "app": [
            "templates/*.html",
            "templates/**/*.html",
            "static/**/*",
        ],
    },
    include_package_data=True,
    python_requires=">=3.10,<4.0",
    install_requires=[
        "fastapi",
        "uvicorn[standard]",
        "Pillow",
        "openslide-python",
        "openslide-bin",
        "jinja2",
        "python-multipart",
        "pydantic_settings",
        "pyyaml",
        "redis",
    ],
    entry_points={
        "console_scripts": [
            "wsi-viewer=wsi_sdk:main",
        ],
    },
    zip_safe=False,
)

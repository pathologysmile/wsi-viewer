import os
from pathlib import Path

static_dir = Path("app/static")
print(f"Checking directory: {static_dir.absolute()}")
print(f"Directory exists: {static_dir.exists()}")
print()

if static_dir.exists():
    print("Files in app/static/:")
    for f in static_dir.iterdir():
        if f.is_file():
            size = f.stat().st_size
            print(f"  - {f.name} ({size / 1024:.1f} KB)")
    
    # Check specific files
    vue_file = static_dir / "vue.global.prod.js"
    osd_file = static_dir / "openseadragon.min.js"
    
    print()
    print(f"vue.global.prod.js exists: {vue_file.exists()}")
    print(f"openseadragon.min.js exists: {osd_file.exists()}")
    
    if vue_file.exists():
        print(f"  Size: {vue_file.stat().st_size / 1024:.1f} KB")
    if osd_file.exists():
        print(f"  Size: {osd_file.stat().st_size / 1024:.1f} KB")
else:
    print("ERROR: app/static directory does not exist!")

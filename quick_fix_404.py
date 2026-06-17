"""Quick fix: Download JS files and verify"""
import urllib.request
import os
from pathlib import Path

def download_with_progress(url, filepath):
    """Download file with simple progress"""
    print(f"Downloading: {os.path.basename(filepath)}")
    
    try:
        response = urllib.request.urlopen(url)
        total_size = int(response.headers.get('Content-Length', 0))
        
        with open(filepath, 'wb') as f:
            downloaded = 0
            while True:
                chunk = response.read(8192)
                if not chunk:
                    break
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    percent = (downloaded / total_size) * 100
                    if int(percent) % 25 == 0 and downloaded > 0:
                        print(f"  Progress: {int(percent)}%")
        
        file_size = os.path.getsize(filepath)
        print(f"✓ Saved: {filepath} ({file_size / 1024:.1f} KB)")
        return True
        
    except Exception as e:
        print(f"✗ Failed: {e}")
        return False

def main():
    print("=" * 60)
    print("WSI Viewer - Quick Fix for 404 Error")
    print("=" * 60)
    print()
    
    # Create directory
    js_dir = Path("app/static/js")
    js_dir.mkdir(parents=True, exist_ok=True)
    print(f"✓ Directory ready: {js_dir}")
    print()
    
    # Download Vue.js
    print("[1/2] Downloading Vue.js...")
    vue_url = "https://unpkg.com/vue@3/dist/vue.global.prod.js"
    vue_path = js_dir / "vue.global.prod.js"
    vue_ok = download_with_progress(vue_url, str(vue_path))
    print()
    
    # Download OpenSeadragon
    print("[2/2] Downloading OpenSeadragon...")
    osd_url = "https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js"
    osd_path = js_dir / "openseadragon.min.js"
    osd_ok = download_with_progress(osd_url, str(osd_path))
    print()
    
    # Summary
    print("=" * 60)
    if vue_ok and osd_ok:
        print("✅ SUCCESS! All files downloaded.")
        print()
        print("Next steps:")
        print("1. Server should auto-reload (it's running with --reload)")
        print("2. In browser, press Ctrl+F5 to hard refresh")
        print("3. Check browser console - errors should be gone")
        print()
        print("If server doesn't reload automatically:")
        print("  - Press Ctrl+C in server terminal")
        print("  - Run: uv run uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload")
    else:
        print("❌ FAILED to download some files")
        print()
        print("Manual download links:")
        if not vue_ok:
            print(f"  Vue.js: {vue_url}")
            print(f"  Save to: {vue_path}")
        if not osd_ok:
            print(f"  OpenSeadragon: {osd_url}")
            print(f"  Save to: {osd_path}")
        print()
        print("Or try:")
        print("  1. Check internet connection")
        print("  2. Use different network (mobile hotspot)")
        print("  3. Download manually via browser")
    
    print("=" * 60)

if __name__ == "__main__":
    main()

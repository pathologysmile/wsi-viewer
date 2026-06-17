"""Download CDN resources locally to avoid network issues"""
import urllib.request
import os
from pathlib import Path

def download_file(url, output_path):
    """Download a file from URL to local path"""
    print(f"Downloading: {url}")
    print(f"Saving to: {output_path}")
    
    try:
        # Create directory if it doesn't exist
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        # Download with progress
        def report_hook(count, block_size, total_size):
            percent = int(count * block_size * 100 / total_size)
            if percent % 10 == 0:  # Print every 10%
                print(f"  Progress: {percent}%")
        
        urllib.request.urlretrieve(url, output_path, reporthook=report_hook)
        
        # Check file size
        file_size = os.path.getsize(output_path)
        print(f"✓ Downloaded successfully ({file_size / 1024 / 1024:.2f} MB)")
        return True
        
    except Exception as e:
        print(f"✗ Download failed: {e}")
        return False

def main():
    print("=" * 70)
    print("Downloading WSI Viewer Dependencies")
    print("=" * 70)
    
    base_dir = Path(__file__).parent / "app" / "static" / "js"
    
    files = [
        {
            "name": "Vue.js",
            "url": "https://unpkg.com/vue@3/dist/vue.global.prod.js",
            "path": base_dir / "vue.global.prod.js"
        },
        {
            "name": "OpenSeadragon",
            "url": "https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js",
            "path": base_dir / "openseadragon.min.js"
        }
    ]
    
    results = []
    for file_info in files:
        print(f"\n[{files.index(file_info) + 1}/{len(files)}] Downloading {file_info['name']}...")
        success = download_file(file_info['url'], str(file_info['path']))
        results.append(success)
    
    print("\n" + "=" * 70)
    if all(results):
        print("✓ All files downloaded successfully!")
        print("\nNext steps:")
        print("1. Edit app/templates/index.html")
        print("2. Replace CDN URLs with local paths:")
        print('   <script src="/static/js/vue.global.prod.js"></script>')
        print('   <script src="/static/js/openseadragon.min.js"></script>')
        print("3. Restart the server")
    else:
        print("✗ Some downloads failed")
        print("\nPlease check your internet connection and try again")
        print("Or manually download the files from the URLs above")
    print("=" * 70)

if __name__ == "__main__":
    main()

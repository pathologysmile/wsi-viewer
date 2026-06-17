"""Check if the web page is accessible and resources load correctly"""
import urllib.request
import json

def check_page():
    """Check main page"""
    print("=" * 60)
    print("Checking WSI Viewer Web Page")
    print("=" * 60)
    
    # Check main page
    try:
        response = urllib.request.urlopen('http://localhost:8010/')
        html = response.read().decode()
        print(f"\n✓ Main page loaded (status: {response.status})")
        print(f"  - HTML length: {len(html)} bytes")
        print(f"  - Contains Vue: {'vue' in html.lower()}")
        print(f"  - Contains OpenSeadragon: {'openseadragon' in html.lower()}")
        print(f"  - Contains app div: {'id=\"app\"' in html}")
    except Exception as e:
        print(f"\n✗ Main page failed: {e}")
        return False
    
    # Check health endpoint
    try:
        response = urllib.request.urlopen('http://localhost:8010/health')
        data = json.loads(response.read().decode())
        print(f"\n✓ Health check: {data['status']}")
    except Exception as e:
        print(f"\n✗ Health check failed: {e}")
    
    # Check API tree endpoint
    try:
        response = urllib.request.urlopen('http://localhost:8010/api/tree')
        data = json.loads(response.read().decode())
        print(f"\n✓ API tree endpoint working")
        print(f"  - Found {len(data)} root directories")
        for root in data:
            print(f"    • {root['name']}: {root['path']}")
    except Exception as e:
        print(f"\n✗ API tree endpoint failed: {e}")
    
    # Check if CDN resources are accessible
    print("\n" + "=" * 60)
    print("Checking CDN Resources (may take a moment)...")
    print("=" * 60)
    
    cdn_urls = [
        ("Vue.js", "https://unpkg.com/vue@3/dist/vue.global.prod.js"),
        ("OpenSeadragon", "https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js"),
    ]
    
    for name, url in cdn_urls:
        try:
            req = urllib.request.Request(url, method='HEAD')
            response = urllib.request.urlopen(req, timeout=5)
            print(f"✓ {name}: Accessible (status: {response.status})")
        except Exception as e:
            print(f"✗ {name}: Failed to access - {e}")
            print(f"  This may cause the page to not load properly!")
    
    print("\n" + "=" * 60)
    print("Troubleshooting Tips:")
    print("=" * 60)
    print("1. Open browser DevTools (F12)")
    print("2. Check Console tab for JavaScript errors")
    print("3. Check Network tab for failed resource loads")
    print("4. Try hard refresh (Ctrl+F5 or Ctrl+Shift+R)")
    print("5. Check if CDN resources are blocked by firewall/proxy")
    print("\nIf CDN resources fail, consider:")
    print("  - Using local copies of Vue.js and OpenSeadragon")
    print("  - Checking network/firewall settings")
    print("  - Using a different network connection")
    print("=" * 60)

if __name__ == "__main__":
    check_page()

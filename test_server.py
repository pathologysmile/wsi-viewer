"""Test script to verify WSI Viewer is running correctly"""
import urllib.request
import json

def test_health():
    """Test health endpoint"""
    print("Testing health endpoint...")
    try:
        response = urllib.request.urlopen('http://localhost:8010/health')
        data = json.loads(response.read().decode())
        print(f"✓ Health check passed: {data['status']}")
        print(f"  - Service: {data['service']}")
        print(f"  - Cache: {data['cache']}")
        return True
    except Exception as e:
        print(f"✗ Health check failed: {e}")
        return False

def test_tree():
    """Test tree endpoint"""
    print("\nTesting tree endpoint...")
    try:
        response = urllib.request.urlopen('http://localhost:8010/api/tree')
        data = json.loads(response.read().decode())
        print(f"✓ Tree endpoint working")
        print(f"  - Found {len(data)} root directories")
        for root in data:
            print(f"    • {root['name']}: {root['path']}")
        return True
    except Exception as e:
        print(f"✗ Tree endpoint failed: {e}")
        return False

def test_main_page():
    """Test main page"""
    print("\nTesting main page...")
    try:
        response = urllib.request.urlopen('http://localhost:8010/')
        html = response.read().decode()
        if 'WSI Browser' in html or 'Vue' in html:
            print("✓ Main page loaded successfully")
            return True
        else:
            print("✗ Main page content unexpected")
            return False
    except Exception as e:
        print(f"✗ Main page failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("WSI Viewer Test Suite")
    print("=" * 60)
    
    results = []
    results.append(test_health())
    results.append(test_tree())
    results.append(test_main_page())
    
    print("\n" + "=" * 60)
    if all(results):
        print("✓ All tests passed!")
        print("\nWSI Viewer is running at: http://localhost:8010")
        print("Open your browser to view the application.")
    else:
        print("✗ Some tests failed")
    print("=" * 60)

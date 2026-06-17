"""
Test script for VTK.js NIfTI viewer
Run this after starting the server to verify the 3D viewer works
"""

import requests
from pathlib import Path

BASE_URL = "http://localhost:8010"

def test_vtk_viewer():
    """Test VTK.js NIfTI viewer endpoints"""
    
    print("=" * 70)
    print("Testing VTK.js NIfTI Viewer Integration")
    print("=" * 70)
    
    # Test file path
    nii_file = Path("D:/wsi-viewer/data/Brats18_2013_2_1_t1.nii").resolve()
    
    if not nii_file.exists():
        print(f"❌ NIfTI file not found: {nii_file}")
        return
    
    print(f"\n✓ Found NIfTI file: {nii_file.name}")
    print(f"  Size: {nii_file.stat().st_size / 1024 / 1024:.2f} MB")
    
    # Test 1: VTK viewer page
    print("\n[Test 1] VTK viewer page (mode=vtk)...")
    try:
        response = requests.get(
            f"{BASE_URL}/nifti-viewer", 
            params={"path": str(nii_file), "mode": "vtk"}
        )
        if response.status_code == 200:
            print("✓ VTK viewer page loaded successfully")
            print(f"  Content length: {len(response.text)} bytes")
            
            # Check if VTK.js is included
            if 'vtk.js' in response.text:
                print("  ✓ VTK.js library included")
            else:
                print("  ⚠ VTK.js library not found in HTML")
            
            # Check if ITK-WASM is included
            if 'itk-wasm' in response.text or 'itk.js' in response.text:
                print("  ✓ ITK-WASM library included")
            else:
                print("  ⚠ ITK-WASM library not found in HTML")
        else:
            print(f"❌ VTK viewer page failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: Simple viewer page (fallback)
    print("\n[Test 2] Simple viewer page (mode=simple)...")
    try:
        response = requests.get(
            f"{BASE_URL}/nifti-viewer", 
            params={"path": str(nii_file), "mode": "simple"}
        )
        if response.status_code == 200:
            print("✓ Simple viewer page loaded successfully")
        else:
            print(f"❌ Simple viewer page failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 3: Default mode (should be vtk)
    print("\n[Test 3] Default viewer mode (no mode parameter)...")
    try:
        response = requests.get(
            f"{BASE_URL}/nifti-viewer", 
            params={"path": str(nii_file)}
        )
        if response.status_code == 200:
            print("✓ Default viewer page loaded")
            if 'vtk.js' in response.text:
                print("  ✓ Default mode uses VTK viewer")
            else:
                print("  ⚠ Default mode may not be using VTK viewer")
        else:
            print(f"❌ Default viewer page failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 4: File serving endpoint
    print("\n[Test 4] NIfTI file serving endpoint...")
    try:
        response = requests.get(
            f"{BASE_URL}/api/nifti/file", 
            params={"path": str(nii_file)},
            stream=True
        )
        if response.status_code == 200:
            content_length = int(response.headers.get('content-length', 0))
            print(f"✓ File serving endpoint working")
            print(f"  Content-Length: {content_length:,} bytes ({content_length / 1024 / 1024:.2f} MB)")
            
            # Verify it's the correct file size
            actual_size = nii_file.stat().st_size
            if content_length == actual_size:
                print(f"  ✓ File size matches ({actual_size:,} bytes)")
            else:
                print(f"  ⚠ File size mismatch: expected {actual_size:,}, got {content_length:,}")
        else:
            print(f"❌ File serving failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 70)
    print("Testing complete!")
    print("=" * 70)
    
    print("\n🎯 Next steps:")
    print("1. Open your browser to:", BASE_URL)
    print("2. Navigate to the data directory")
    print("3. Click on Brats18_2013_2_1_t1.nii")
    print("4. The VTK.js 3D viewer should open in a new tab")
    print("\n✨ Features available:")
    print("  • 2D slice browsing (Axial/Coronal/Sagittal)")
    print("  • Window/Level adjustment")
    print("  • Zoom and pan")
    print("  • Fullscreen mode")
    print("\n⚠️  Note: First load may take a few seconds to initialize VTK.js")

if __name__ == "__main__":
    try:
        test_vtk_viewer()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()

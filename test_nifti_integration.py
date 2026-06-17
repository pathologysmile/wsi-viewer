"""
Test script for NIfTI integration
Run this to verify that NIfTI files are properly detected and can be viewed
"""

import requests
import json
from pathlib import Path

BASE_URL = "http://localhost:8010"

def test_nifti_endpoints():
    """Test all NIfTI-related endpoints"""
    
    print("=" * 60)
    print("Testing NIfTI Integration")
    print("=" * 60)
    
    # Test file path (the .nii file in data directory)
    nii_file = Path("D:/wsi-viewer/data/Brats18_2013_2_1_t1.nii").resolve()
    
    if not nii_file.exists():
        print(f"❌ NIfTI file not found: {nii_file}")
        return
    
    print(f"\n✓ Found NIfTI file: {nii_file.name}")
    print(f"  Size: {nii_file.stat().st_size / 1024 / 1024:.2f} MB")
    
    # Test 1: Check if file appears in directory listing
    print("\n[Test 1] Directory listing...")
    try:
        response = requests.get(f"{BASE_URL}/api/dir", params={"path": str(nii_file.parent)})
        if response.status_code == 200:
            files = response.json()
            nii_files = [f for f in files if f['name'].endswith('.nii') or f['name'].endswith('.nii.gz')]
            if nii_files:
                print(f"✓ Found {len(nii_files)} NIfTI file(s) in directory listing")
                for f in nii_files:
                    print(f"  - {f['name']}")
            else:
                print("⚠ No NIfTI files found in directory listing")
        else:
            print(f"❌ Directory listing failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 2: Get NIfTI metadata
    print("\n[Test 2] NIfTI metadata endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/api/nifti/meta", params={"path": str(nii_file)})
        if response.status_code == 200:
            meta = response.json()
            print("✓ Metadata retrieved successfully:")
            print(f"  Filename: {meta.get('filename')}")
            print(f"  Format: {meta.get('format')}")
            print(f"  Size: {meta.get('size_human')}")
            if 'dimensions' in meta:
                print(f"  Dimensions: {' × '.join(map(str, meta['dimensions']))}")
            if 'voxel_sizes' in meta:
                print(f"  Voxel sizes: {' × '.join([f'{v:.3f}' for v in meta['voxel_sizes']])} mm")
        else:
            print(f"❌ Metadata request failed: {response.status_code}")
            print(f"  Response: {response.text}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 3: NIfTI viewer page
    print("\n[Test 3] NIfTI viewer page...")
    try:
        response = requests.get(f"{BASE_URL}/nifti-viewer", params={"path": str(nii_file)})
        if response.status_code == 200:
            print("✓ NIfTI viewer page loaded successfully")
            print(f"  Content length: {len(response.text)} bytes")
        else:
            print(f"❌ Viewer page failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    # Test 4: File download endpoint
    print("\n[Test 4] File download endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/api/nifti/download", params={"path": str(nii_file)}, stream=True)
        if response.status_code == 200:
            content_length = int(response.headers.get('content-length', 0))
            print(f"✓ Download endpoint working")
            print(f"  File size: {content_length / 1024 / 1024:.2f} MB")
        else:
            print(f"❌ Download failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("Testing complete!")
    print("=" * 60)
    print("\nNext steps:")
    print("1. Open your browser to:", BASE_URL)
    print("2. Navigate to the data directory")
    print("3. Click on the .nii file")
    print("4. It should open the NIfTI viewer in a new tab")
    print("\nNote: Full 3D visualization requires additional setup.")
    print("For now, you can download the file and view it in:")
    print("  - ITK-SNAP: http://www.itksnap.org/")
    print("  - 3D Slicer: https://download.slicer.org/")

if __name__ == "__main__":
    try:
        test_nifti_endpoints()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()

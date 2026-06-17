import urllib.request
import os

print("Downloading Vue.js...")
try:
    urllib.request.urlretrieve(
        "https://unpkg.com/vue@3/dist/vue.global.prod.js",
        "app/static/js/vue.global.prod.js"
    )
    print("OK: vue.global.prod.js")
except Exception as e:
    print(f"FAIL: {e}")

print("\nDownloading OpenSeadragon...")
try:
    urllib.request.urlretrieve(
        "https://cdn.jsdelivr.net/npm/openseadragon@5.0.1/build/openseadragon/openseadragon.min.js",
        "app/static/js/openseadragon.min.js"
    )
    print("OK: openseadragon.min.js")
except Exception as e:
    print(f"FAIL: {e}")

print("\nDone! Refresh browser with Ctrl+F5")

"""
WSI Browser 快速测试脚本
用于验证服务器是否正常运行
"""
import urllib.request
import json
import sys

BASE_URL = "http://localhost:8010"

def test_health():
    """测试健康检查端点"""
    print("🔍 测试健康检查...")
    try:
        response = urllib.request.urlopen(f"{BASE_URL}/health")
        data = json.loads(response.read().decode())
        print(f"✅ 健康检查通过: {data['status']}")
        print(f"   - 缓存类型: {data['cache']}")
        print(f"   - NFS 状态: {data.get('nfs_mounts', 'N/A')}")
        return True
    except Exception as e:
        print(f"❌ 健康检查失败: {e}")
        return False

def test_tree():
    """测试目录树 API"""
    print("\n📂 测试目录树 API...")
    try:
        response = urllib.request.urlopen(f"{BASE_URL}/api/tree")
        data = json.loads(response.read().decode())
        print(f"✅ 目录树获取成功")
        print(f"   - 根目录数量: {len(data)}")
        if data:
            for root in data:
                print(f"   - {root['name']}: {root['path']}")
                print(f"     切片数: {root.get('slide_count', 0)}")
        return True
    except Exception as e:
        print(f"❌ 目录树获取失败: {e}")
        return False

def test_ui():
    """测试 Web UI 是否可访问"""
    print("\n🌐 测试 Web UI...")
    try:
        response = urllib.request.urlopen(BASE_URL)
        html = response.read().decode()
        if "WSI Browser" in html or "Vue" in html:
            print(f"✅ Web UI 可访问")
            print(f"   - URL: {BASE_URL}")
            return True
        else:
            print(f"❌ Web UI 内容异常")
            return False
    except Exception as e:
        print(f"❌ Web UI 访问失败: {e}")
        return False

def main():
    print("=" * 60)
    print("WSI Browser - 快速测试")
    print("=" * 60)
    
    results = []
    
    # 运行测试
    results.append(("健康检查", test_health()))
    results.append(("目录树 API", test_tree()))
    results.append(("Web UI", test_ui()))
    
    # 汇总结果
    print("\n" + "=" * 60)
    print("测试结果汇总:")
    print("=" * 60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{name:20s} {status}")
    
    print("=" * 60)
    print(f"总计: {passed}/{total} 测试通过")
    
    if passed == total:
        print("\n🎉 所有测试通过！服务运行正常。")
        print(f"\n👉 现在可以访问: {BASE_URL}")
        print(f"👉 将 WSI 文件放入: D:\\wsi-viewer\\data")
        return 0
    else:
        print("\n⚠️  部分测试失败，请检查服务器状态。")
        return 1

if __name__ == "__main__":
    sys.exit(main())

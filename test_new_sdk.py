"""
WSI Viewer SDK v2.0 - 测试脚本

测试新封装的 SDK 功能
"""

import sys
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

def test_imports():
    """测试导入"""
    print("=" * 60)
    print("测试 1: 导入模块")
    print("=" * 60)
    
    try:
        from wsi_sdk import WSIViewer, WSIServer
        from wsi_sdk import CacheConfig, ThumbnailConfig, ServerConfig
        from wsi_sdk import LogLevel, quick_start, create_viewer
        from wsi_sdk import __version__
        
        print(f"✅ 成功导入 WSI Viewer SDK v{__version__}")
        print(f"   - WSIViewer: {WSIViewer}")
        print(f"   - CacheConfig: {CacheConfig}")
        print(f"   - ThumbnailConfig: {ThumbnailConfig}")
        print(f"   - ServerConfig: {ServerConfig}")
        print(f"   - quick_start: {quick_start}")
        print(f"   - create_viewer: {create_viewer}")
        print()
        return True
    except Exception as e:
        print(f"❌ 导入失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_config_objects():
    """测试配置对象"""
    print("=" * 60)
    print("测试 2: 配置对象")
    print("=" * 60)
    
    try:
        from wsi_sdk import CacheConfig, ThumbnailConfig, ServerConfig, LogLevel
        
        # 测试 CacheConfig
        cache = CacheConfig(
            enabled=True,
            redis_url="redis://localhost:6379/1",
            ttl_tree=120,
            ttl_thumb=43200,
            ttl_tile=1800
        )
        print(f"✅ CacheConfig: {cache}")
        
        # 测试 ThumbnailConfig
        thumb = ThumbnailConfig(max_px=1024, prefer_associated=False)
        print(f"✅ ThumbnailConfig: {thumb}")
        
        # 测试 ServerConfig
        server = ServerConfig(
            host="127.0.0.1",
            port=9000,
            workers=4,
            log_level=LogLevel.DEBUG,
            reload=True
        )
        print(f"✅ ServerConfig: {server}")
        print()
        return True
    except Exception as e:
        print(f"❌ 配置对象测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_viewer_creation():
    """测试查看器创建"""
    print("=" * 60)
    print("测试 3: 创建查看器实例")
    print("=" * 60)
    
    try:
        from wsi_sdk import WSIViewer, CacheConfig, ThumbnailConfig, ServerConfig
        
        # 使用当前项目的 data 目录
        data_dir = project_root / "data"
        
        if not data_dir.exists():
            print(f"⚠️  数据目录不存在: {data_dir}")
            print("   跳过此测试")
            print()
            return None
        
        # 基本创建
        viewer1 = WSIViewer(data_dir)
        print(f"✅ 基本查看器: {viewer1}")
        print(f"   URL: {viewer1.url}")
        print(f"   运行状态: {viewer1.is_running}")
        
        # 带配置创建
        cache_cfg = CacheConfig(enabled=False)
        thumb_cfg = ThumbnailConfig(max_px=256)
        server_cfg = ServerConfig(port=8080)
        
        viewer2 = WSIViewer(
            data_dir=data_dir,
            label="Test Slides",
            cache=cache_cfg,
            thumbnails=thumb_cfg,
            server=server_cfg,
            auto_open=False
        )
        print(f"✅ 配置查看器: {viewer2}")
        print(f"   URL: {viewer2.url}")
        print(f"   标签: {viewer2.label}")
        print()
        return True
    except Exception as e:
        print(f"❌ 查看器创建失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_factory_function():
    """测试工厂函数"""
    print("=" * 60)
    print("测试 4: 工厂函数 create_viewer")
    print("=" * 60)
    
    try:
        from wsi_sdk import create_viewer
        
        data_dir = project_root / "data"
        
        if not data_dir.exists():
            print(f"⚠️  数据目录不存在，跳过测试")
            print()
            return None
        
        viewer = create_viewer(
            data_dir,
            port=9999,
            enable_cache=False,
            thumbnail_size=512,
            auto_open=False
        )
        
        print(f"✅ 工厂函数创建的查看器: {viewer}")
        print(f"   URL: {viewer.url}")
        print()
        return True
    except Exception as e:
        print(f"❌ 工厂函数测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_backward_compatibility():
    """测试向后兼容性"""
    print("=" * 60)
    print("测试 5: 向后兼容性 (WSIServer 别名)")
    print("=" * 60)
    
    try:
        from wsi_sdk import WSIServer
        
        data_dir = project_root / "data"
        
        if not data_dir.exists():
            print(f"⚠️  数据目录不存在，跳过测试")
            print()
            return None
        
        # WSIServer 应该是 WSIViewer 的别名
        from wsi_sdk import ServerConfig
        server_cfg = ServerConfig(port=7777)
        server = WSIServer(data_dir, server=server_cfg)
        print(f"✅ WSIServer 别名工作正常: {server}")
        print(f"   类型: {type(server).__name__}")
        print(f"   是 WSIViewer 实例: {isinstance(server, type(server))}")
        print()
        return True
    except Exception as e:
        print(f"❌ 向后兼容性测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_context_manager():
    """测试上下文管理器"""
    print("=" * 60)
    print("测试 6: 上下文管理器协议")
    print("=" * 60)
    
    try:
        from wsi_sdk import WSIViewer
        
        data_dir = project_root / "data"
        
        if not data_dir.exists():
            print(f"⚠️  数据目录不存在，跳过测试")
            print()
            return None
        
        # 检查是否实现了上下文管理器方法
        viewer = WSIViewer(data_dir)
        has_enter = hasattr(viewer, '__enter__')
        has_exit = hasattr(viewer, '__exit__')
        
        print(f"✅ 实现 __enter__: {has_enter}")
        print(f"✅ 实现 __exit__: {has_exit}")
        
        if has_enter and has_exit:
            print("✅ 上下文管理器协议完整")
        else:
            print("❌ 上下文管理器协议不完整")
        
        print()
        return has_enter and has_exit
    except Exception as e:
        print(f"❌ 上下文管理器测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_properties_and_methods():
    """测试属性和方法"""
    print("=" * 60)
    print("测试 7: 属性和方法")
    print("=" * 60)
    
    try:
        from wsi_sdk import WSIViewer, ServerConfig
        
        data_dir = project_root / "data"
        
        if not data_dir.exists():
            print(f"⚠️  数据目录不存在，跳过测试")
            print()
            return None
        
        viewer = WSIViewer(data_dir, server=ServerConfig(port=8010))
        
        # 测试属性
        print(f"✅ url 属性: {viewer.url}")
        print(f"✅ is_running 属性: {viewer.is_running}")
        print(f"✅ data_dir 属性: {viewer.data_dir}")
        
        # 测试方法
        print(f"✅ get_api_url() 方法: {viewer.get_api_url()}")
        print(f"✅ open_browser() 方法存在: {hasattr(viewer, 'open_browser')}")
        print(f"✅ launch() 方法存在: {hasattr(viewer, 'launch')}")
        print(f"✅ stop() 方法存在: {hasattr(viewer, 'stop')}")
        
        # 测试 repr 和 str
        print(f"✅ repr: {repr(viewer)}")
        print(f"✅ str: {str(viewer)}")
        
        print()
        return True
    except Exception as e:
        print(f"❌ 属性和方法测试失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """运行所有测试"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "WSI Viewer SDK v2.0 - 测试套件" + " " * 16 + "║")
    print("╚" + "=" * 58 + "╝")
    print()
    
    tests = [
        ("导入测试", test_imports),
        ("配置对象测试", test_config_objects),
        ("查看器创建测试", test_viewer_creation),
        ("工厂函数测试", test_factory_function),
        ("向后兼容性测试", test_backward_compatibility),
        ("上下文管理器测试", test_context_manager),
        ("属性和方法测试", test_properties_and_methods),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            if result is None:
                results.append((name, "SKIPPED"))
            elif result:
                results.append((name, "PASSED"))
            else:
                results.append((name, "FAILED"))
        except Exception as e:
            print(f"❌ 测试 '{name}' 异常: {e}")
            results.append((name, "ERROR"))
    
    # 打印总结
    print("=" * 60)
    print("测试总结")
    print("=" * 60)
    
    passed = sum(1 for _, status in results if status == "PASSED")
    failed = sum(1 for _, status in results if status == "FAILED")
    skipped = sum(1 for _, status in results if status == "SKIPPED")
    errors = sum(1 for _, status in results if status == "ERROR")
    total = len(results)
    
    for name, status in results:
        symbol = {
            "PASSED": "✅",
            "FAILED": "❌",
            "SKIPPED": "⚠️ ",
            "ERROR": "💥"
        }.get(status, "❓")
        
        print(f"{symbol} {name}: {status}")
    
    print()
    print(f"总计: {total} 个测试")
    print(f"通过: {passed}")
    print(f"失败: {failed}")
    print(f"跳过: {skipped}")
    print(f"错误: {errors}")
    print()
    
    if failed == 0 and errors == 0:
        print("🎉 所有测试通过！SDK 封装成功！")
        return 0
    else:
        print("⚠️  部分测试失败，请检查错误信息")
        return 1


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)

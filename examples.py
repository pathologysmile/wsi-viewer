"""
WSI Viewer SDK 使用示例

这个文件展示了如何使用 WSI Viewer SDK
"""

from wsi_sdk import WSIServer, quick_start


def example_basic():
    """基本用法 - 启动服务器并访问"""
    # 创建服务器实例
    server = WSIServer(
        data_dir="D:/wsi-viewer-main/data",  # 你的 WSI 文件目录
        label="My Slides",
        port=8010
    )
    
    # 启动服务器（后台运行）
    server.start()
    
    print(f"服务器已启动，访问: {server.get_url()}")
    print("按 Ctrl+C 停止服务器...")
    
    try:
        # 保持运行
        import time
        while server.is_running:
            time.sleep(1)
    except KeyboardInterrupt:
        server.stop()
        print("\n服务器已停止")


def example_context_manager():
    """使用上下文管理器"""
    with WSIServer(
        data_dir="D:/wsi-viewer-main/data",
        port=8010
    ) as server:
        print(f"服务器运行在: {server.get_url()}")
        print("按 Ctrl+C 停止...")
        
        try:
            import time
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            pass


def example_quick_start():
    """快速启动（阻塞模式）"""
    # 这会阻塞当前线程，直到服务器停止
    quick_start(
        data_dir="D:/wsi-viewer-main/data",
        label="病理切片",
        port=8010,
        workers=4  # 使用 4 个工作进程提高性能
    )


def example_with_cache():
    """启用 Redis 缓存"""
    server = WSIServer(
        data_dir="D:/wsi-viewer-main/data",
        enable_cache=True,
        redis_url="redis://localhost:6379/0",
        port=8010
    )
    server.start()
    
    print(f"服务器已启动（带缓存），访问: {server.get_url()}")


def example_custom_settings():
    """自定义配置"""
    server = WSIServer(
        data_dir="D:/wsi-viewer-main/data",
        label="研究切片",
        host="127.0.0.1",  # 只监听本地
        port=9000,
        workers=2,
        thumbnail_max_px=256,  # 更小的缩略图
        exclude=["__pycache__", "*.tmp", ".git", "*.zip"],
        extensions=[".svs", ".tif", ".ndpi"],  # 只支持这些格式
        log_level="debug"
    )
    server.start()
    
    print(f"自定义服务器已启动: {server.get_url()}")


if __name__ == "__main__":
    print("WSI Viewer SDK 示例")
    print("=" * 50)
    print("\n选择一个示例运行:")
    print("1. 基本用法")
    print("2. 上下文管理器")
    print("3. 快速启动")
    print("4. 启用缓存")
    print("5. 自定义配置")
    
    choice = input("\n请输入选项 (1-5): ").strip()
    
    examples = {
        "1": example_basic,
        "2": example_context_manager,
        "3": example_quick_start,
        "4": example_with_cache,
        "5": example_custom_settings,
    }
    
    if choice in examples:
        print("\n启动示例...\n")
        examples[choice]()
    else:
        print("无效的选项")

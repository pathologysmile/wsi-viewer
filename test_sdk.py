"""
WSI Viewer SDK 快速测试脚本

这个脚本演示如何用最少的代码启动 WSI Viewer
"""

from wsi_sdk import WSIServer
import time

def main():
    print("=" * 60)
    print("WSI Viewer SDK - 快速测试")
    print("=" * 60)
    
    # 数据目录路径
    data_dir = r"D:\deepzoom\WSI_DIRECTORY"
    
    print(f"\n数据目录: {data_dir}")
    print("正在启动服务器...")
    
    try:
        # 创建服务器实例
        server = WSIServer(
            data_dir=data_dir,
            label="测试切片",
            port=8010,
            workers=1
        )
        
        # 启动服务器（后台运行）
        server.start()
        
        print(f"\n✓ 服务器已启动!")
        print(f"✓ 访问地址: {server.get_url()}")
        print(f"\n请在浏览器中打开上述地址查看 WSI 文件")
        print(f"\n按 Ctrl+C 停止服务器...\n")
        
        # 保持运行
        while True:
            time.sleep(1)
            
    except KeyboardInterrupt:
        print("\n\n正在停止服务器...")
        server.stop()
        print("服务器已停止")
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

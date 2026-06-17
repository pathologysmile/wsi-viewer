# WSI 与 GeoJSON 标注叠加指南

本指南介绍如何使用 Python、OpenSlide 和 Matplotlib 在浏览器外快速查看全切片图像（WSI）并叠加 GeoJSON 格式的病理标注。

## 🛠️ 环境准备

确保已安装以下依赖库：

```bash
pip install openslide-python geopandas matplotlib pillow numpy
```

> **注意**：在 Windows 系统上，你需要先下载 [OpenSlide 二进制文件](https://openslide.org/download/)，并将其 `bin` 目录添加到系统的 `PATH` 环境变量中，否则 `openslide-python` 将无法运行。

## 📜 完整脚本示例

创建一个名为 `view_wsi_with_geojson.py` 的文件，并粘贴以下代码：

```python
import openslide
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
import sys
import os

def load_and_display_wsi(slide_path, geojson_path, level=0, region=None):
    """
    加载 WSI 并叠加 GeoJSON 标注进行显示。
    
    参数:
    slide_path (str): WSI 文件路径 (如 .svs, .ndpi)
    geojson_path (str): GeoJSON 标注文件路径
    level (int): 读取的层级 (0 为最高分辨率)
    region (tuple): 读取区域 (x, y, width, height)，默认为 None (读取整个层级)
    """
    
    # 1. 检查文件是否存在
    if not os.path.exists(slide_path):
        print(f"错误: 找不到 WSI 文件 {slide_path}")
        return
    if not os.path.exists(geojson_path):
        print(f"错误: 找不到 GeoJSON 文件 {geojson_path}")
        return

    print(f"正在加载 WSI: {slide_path} ...")
    try:
        slide = openslide.open_slide(slide_path)
    except Exception as e:
        print(f"打开 WSI 失败: {e}")
        return

    # 2. 确定读取区域
    if region is None:
        # 默认读取整个层级的缩略图或指定层级
        # 注意：直接读取 level 0 可能会因为内存不足而崩溃，建议先读取低层级或指定区域
        level_count = slide.level_count
        # 选择一个适中的层级以避免内存溢出 (例如倒数第二层)
        display_level = min(level, level_count - 1)
        w, h = slide.level_dimensions[display_level]
        x, y = 0, 0
        print(f"使用层级 {display_level}, 尺寸: {w}x{h}")
    else:
        x, y, w, h = region
        display_level = level
        print(f"读取区域: x={x}, y={y}, w={w}, h={h}")

    # 3. 读取图像数据
    print("正在从 OpenSlide 读取图像数据...")
    try:
        # read_region 返回 PIL Image
        tile = slide.read_region((x, y), display_level, (w, h))
        # 转换为 RGBA 到 RGB (如果需要)
        if tile.mode == 'RGBA':
            tile = tile.convert('RGB')
        img_array = np.array(tile)
    except Exception as e:
        print(f"读取图像区域失败: {e}")
        slide.close()
        return

    # 4. 加载 GeoJSON
    print(f"正在加载 GeoJSON: {geojson_path} ...")
    try:
        gdf = gpd.read_file(geojson_path)
    except Exception as e:
        print(f"加载 GeoJSON 失败: {e}")
        slide.close()
        return

    # 5. 坐标转换 (关键步骤)
    # GeoJSON 通常使用像素坐标 (相对于 Level 0) 或物理坐标。
    # 如果 GeoJSON 是基于 Level 0 的像素坐标，我们需要将其缩放到当前 display_level
    downsample = slide.level_downsamples[display_level]
    print(f"当前层级下采样倍数: {downsample}")

    # 创建一个与图像尺寸匹配的坐标系用于绘图
    fig, ax = plt.subplots(figsize=(12, 12))
    
    # 显示 WSI 图像
    # extent 用于将图像映射到正确的坐标空间 [left, right, bottom, top]
    ax.imshow(img_array, extent=[x, x + w * downsample, y + h * downsample, y])
    
    # 6. 处理 GeoJSON 坐标并绘制
    # 假设 GeoJSON 坐标是 Level 0 的像素坐标
    # 我们需要确保 gdf 的坐标系与 imshow 的 extent 匹配
    
    # 如果 gdf 已经是像素坐标且基于 Level 0，直接绘制即可，
    # 但要注意 matplotlib 的 y 轴方向可能与图像坐标相反。
    # 通常 WSI 坐标原点在左上角，而 matplotlib 默认原点在左下角。
    # imshow 设置了 extent 后会自动处理 y 轴翻转。
    
    try:
        gdf.plot(ax=ax, edgecolor='red', facecolor='none', linewidth=2, alpha=0.8)
        print("GeoJSON 标注已叠加。")
    except Exception as e:
        print(f"绘制 GeoJSON 时出错: {e}")
        print("提示: 请检查 GeoJSON 的坐标系统是否与 WSI 像素坐标匹配。")

    # 7. 设置标题和显示
    plt.title(f"WSI View (Level {display_level}) with GeoJSON Overlay")
    plt.axis('off') # 关闭坐标轴显示
    plt.tight_layout()
    plt.show()
    
    slide.close()
    print("完成。")

if __name__ == "__main__":
    # --- 配置部分 ---
    # 请替换为你的实际文件路径
    WSI_FILE = "file.svs"       # 你的 WSI 文件
    GEOJSON_FILE = "annotation.geojson" # 你的 GeoJSON 文件
    
    # 执行函数
    load_and_display_wsi(WSI_FILE, GEOJSON_FILE)
```

## 💡 关键技术点

1.  **内存优化**：WSI 文件通常极大（数 GB）。脚本通过选择较低的 `display_level` 或指定 `region` 来避免一次性加载整个 Level 0 导致内存溢出。
2.  **坐标对齐**：
    *   `openslide` 的坐标原点通常在左上角。
    *   `matplotlib` 的 `imshow` 配合 `extent` 参数可以将图像映射回 Level 0 的全局坐标空间。
    *   通过 `slide.level_downsamples[display_level]` 计算缩放倍数，确保 GeoJSON 标注能准确落在对应的解剖结构上。
3.  **可视化定制**：你可以修改 `gdf.plot()` 中的 `edgecolor`（边框颜色）、`facecolor`（填充颜色）和 `linewidth`（线宽）来适应不同的标注类型（如肿瘤区域、淋巴细胞等）。

## 🚀 进阶建议

*   **交互式查看**：如果需要缩放和平移，建议使用本项目集成的 **OpenSeadragon** Web 查看器，或者使用 Python 的 `napari` 库。
*   **批量处理**：可以结合 `glob` 模块遍历文件夹，批量生成带有标注的缩略图并保存为 PNG/JPG。
*   **格式支持**：除了 `.svs`，该脚本同样支持 `.ndpi`, `.scn`, `.mrxs` 等 OpenSlide 支持的格式。

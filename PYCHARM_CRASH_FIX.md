# PyCharm 闪退问题诊断与解决方案

## 问题描述
每次运行项目时 PyCharm 闪退。

## 诊断结果

### 1. 项目结构分析
- ✅ 项目配置正常
- ✅ Python 环境正常 (Python 3.10.11)
- ✅ 依赖包已安装
- ✅ 服务器可以正常启动
- ⚠️ 项目包含大型子模块：
  - `Slicer-main/` - 3D Slicer 源代码（大型 C++/Python 项目）
  - `itksnap-master/` - ITK-SNAP 源代码（大型 C++ 项目）
  - `.venv/` - Python 虚拟环境

### 2. 可能的闪退原因

#### 原因 1: 内存不足（最可能）
PyCharm 尝试索引整个项目，包括：
- Slicer-main: 数千个 C++ 和 Python 文件
- itksnap-master: 大量 C++ 文件
- .venv: Python 包文件

这会导致：
- 内存使用激增
- IDE 响应缓慢
- 最终崩溃

#### 原因 2: 索引冲突
- PyCharm 同时索引多个大型代码库
- 索引过程占用大量 CPU 和内存资源

#### 原因 3: Python 解释器问题
- 虚拟环境路径可能被重复索引
- 解释器配置可能不正确

## 解决方案

### 方案 1: 排除大型目录（推荐）⭐

在 PyCharm 中排除不需要索引的目录：

1. **打开项目设置**
   - File → Settings (Ctrl+Alt+S)
   - 或右键点击项目根目录 → Mark Directory as → Excluded

2. **排除以下目录**：
   ```
   - Slicer-main/      # 除非你需要编辑 Slicer 源码
   - itksnap-master/   # 除非你需要编辑 ITK-SNAP 源码
   - .venv/           # Python 虚拟环境（应该自动排除）
   - data/            # 大型 WSI 文件
   ```

3. **操作步骤**：
   - 在项目视图中右键点击 `Slicer-main` 文件夹
   - 选择 "Mark Directory as" → "Excluded"
   - 对 `itksnap-master` 重复同样操作
   - 重启 PyCharm

### 方案 2: 增加 PyCharm 内存限制

1. **找到 vmoptions 文件**：
   - Help → Edit Custom VM Options
   - 或手动编辑：`%APPDATA%\JetBrains\PyCharm*\pycharm64.exe.vmoptions`

2. **增加内存配置**：
   ```
   -Xms512m
   -Xmx4096m
   -XX:ReservedCodeCacheSize=512m
   ```

3. **重启 PyCharm**

### 方案 3: 禁用不必要的插件

1. **打开插件设置**：
   - File → Settings → Plugins

2. **禁用不需要的插件**：
   - Database Tools and SQL
   - Docker
   - Kubernetes
   - VCS 相关插件（如果不用）
   - 其他不使用的插件

3. **重启 PyCharm**

### 方案 4: 清除缓存并重建索引

1. **清除缓存**：
   - File → Invalidate Caches / Restart
   - 勾选所有选项
   - 点击 "Invalidate and Restart"

2. **等待重新索引完成**
   - 不要在索引过程中进行其他操作
   - 确保有足够的磁盘空间

### 方案 5: 创建轻量级项目配置

如果你只需要编辑 `app/` 和 `wsi_sdk/` 目录：

1. **关闭当前项目**

2. **只打开需要的目录**：
   - File → Open
   - 选择 `D:\wsi-viewer\app` 目录
   - 或选择 `D:\wsi-viewer` 但排除大型子模块

3. **配置项目结构**：
   - File → Project Structure
   - 只添加需要的内容根目录

### 方案 6: 使用命令行运行（临时方案）

如果 PyCharm 仍然崩溃，可以使用命令行运行：

```powershell
# 激活虚拟环境
.venv\Scripts\Activate.ps1

# 运行服务器
python -m uvicorn app.main:app --host 0.0.0.0 --port 8010 --reload

# 或使用启动脚本
.\start.ps1
```

然后在浏览器中访问：http://localhost:8010

## 推荐的配置步骤（按优先级）

### 立即执行（必须）：

1. **排除大型目录**：
   ```
   ✓ 右键 Slicer-main → Mark Directory as → Excluded
   ✓ 右键 itksnap-master → Mark Directory as → Excluded
   ✓ 确认 .venv 已被排除
   ```

2. **清除缓存**：
   ```
   ✓ File → Invalidate Caches / Restart
   ```

3. **增加内存**（如果第1步不够）：
   ```
   ✓ Help → Edit Custom VM Options
   ✓ 添加：-Xmx4096m
   ```

### 长期优化：

4. **考虑分离项目**：
   - 如果需要编辑 Slicer，单独打开 Slicer-main 作为独立项目
   - wsi-viewer 项目只保留核心代码

5. **使用 .gitignore 和 .idea 配置**：
   - 确保大型目录不在版本控制中
   - 配置 PyCharm 自动排除规则

## 验证修复

完成上述步骤后：

1. **重启 PyCharm**
2. **等待索引完成**（查看底部状态栏）
3. **尝试运行项目**：
   - 创建 Run Configuration
   - Script path: `D:\wsi-viewer\app\main.py`
   - 或使用 uvicorn 配置
4. **观察是否还闪退**

## 如果问题仍然存在

### 收集诊断信息：

1. **查看 PyCharm 日志**：
   ```
   Help → Show Log in Explorer
   查看 idea.log 文件的最后几行
   ```

2. **检查 Windows 事件日志**：
   ```powershell
   Get-EventLog -LogName Application -Source "Application Error" -Newest 10 | 
   Where-Object {$_.Message -like "*pycharm*"} | 
   Format-List TimeGenerated, Message
   ```

3. **检查内存使用**：
   - 打开任务管理器
   - 观察 PyCharm 的内存使用情况
   - 记录崩溃前的内存峰值

### 联系支持：

如果以上方法都无效：
- 提供 PyCharm 日志文件
- 提供系统配置（CPU、内存）
- 提供 PyCharm 版本信息

## 附加建议

### 对于本项目：

1. **Slicer 集成**：
   - 如果只是调用 Slicer API，不需要索引其源码
   - 可以通过 pip 安装 slicer 包
   - 或者使用外部工具引用

2. **数据文件管理**：
   - `data/` 目录中的 WSI 文件很大
   - 建议在 PyCharm 中排除此目录
   - 使用外部文件浏览器管理数据

3. **虚拟环境**：
   - 确保 PyCharm 使用正确的解释器
   - File → Settings → Project → Python Interpreter
   - 选择 `.venv\Scripts\python.exe`

## 总结

**最可能的原因**：PyCharm 尝试索引 Slicer-main 和 itksnap-master 等大型目录导致内存溢出。

**最快的解决方案**：排除这些目录并清除缓存。

**预计解决时间**：5-10 分钟

---

**最后更新**: 2026-05-02
**项目**: WSI Viewer
**PyCharm 版本**: 需要确认

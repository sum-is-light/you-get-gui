# YouGet Downloader - Sci-Fi Edition

一个基于 you-get 的科幻风格 GUI 下载工具，支持多平台视频下载，支持清晰度选择、cookies 认证等高级功能。

![alt text](asset/image.png)
## 📦 功能特性

### 核心功能
- **多平台支持**：支持 B 站、YouTube、优酷等多个视频平台
- **清晰度选择**：可选择不同清晰度的视频格式
- **cookies 认证**：支持登录认证，获取高清视频
- **下载管理**：实时显示下载进度和日志
- **多语言支持**：中英文界面切换

### 技术特性
- **科幻风格界面**：深色背景 + 霓虹蓝配色
- **响应式布局**：优化的窗口布局和组件排列
- **后台下载**：多线程下载，不阻塞界面
- **错误处理**：完善的错误提示和异常处理

## 🚀 快速开始

### 环境要求
- Python 3.11+
- you-get
- tkinter (Python 标准库)

### 安装依赖
```bash
# 安装依赖
uv install -r requirements.txt
```

### 运行程序
```bash
# 直接运行 GUI
python src/gui.py
```

## 📖 使用指南

### 基本操作
1. **输入视频地址**：在 "视频地址" 输入框中粘贴视频链接
2. **选择下载路径**：点击 "◇" 按钮选择保存目录
3. **选择清晰度**：点击 "选择清晰度" 按钮，在弹出的窗口中选择合适的清晰度
4. **配置高级选项**：
   - **合并视频流**：勾选是否合并视频和音频
   - **超时设置**：设置下载超时时间（默认 600 秒）
   - **播放器设置**：指定播放器（可选）
   - **Cookies 设置**：点击 "◇" 按钮选择 cookies.txt 文件（用于获取高清视频）
5. **开始下载**：点击 "开始下载" 按钮

### 语言切换
- 点击右上角的 "EN / 中文" 按钮切换界面语言

### 清晰度选择
1. 输入视频地址后，点击 "选择清晰度" 按钮
2. 等待加载清晰度选项
3. 在弹出的窗口中选择想要的清晰度
4. 点击 "SELECT" 按钮确认

### Cookies 使用
1. 在浏览器中登录需要的网站（如 B 站）
2. 使用浏览器插件（如 EditThisCookie）导出 cookies 为 cookies.txt 文件
3. 在 GUI 中点击 cookies 输入框旁边的 "◇" 按钮
4. 选择导出的 cookies.txt 文件
5. 现在可以获取到需要登录才能看到的高清清晰度选项

## 🔧 开发指南

### 项目结构
```
you-get/
├── src/
│   ├── __init__.py      # 包初始化
│   └── gui.py           # 科幻风格 GUI 主程序
├── main.py              # 主程序
└── README.md            # 项目文档
```

### 核心模块
- **gui.py**：主 GUI 程序，包含所有界面和逻辑
- **__init__.py**：包初始化文件

### 主要类和方法
- **SciFiDownloader**：主 GUI 类
  - `_create_widgets()`：创建 GUI 组件
  - `_select_quality()`：选择视频清晰度
  - `_start_download()`：开始下载任务
  - `_download_worker()`：后台下载线程
  - `_log()`：记录日志信息

### 技术栈
- **Python**：核心编程语言
- **tkinter**：GUI 框架
- **you-get**：视频下载核心库
- **threading**：多线程处理

### 其他bash 命令
** 打包为可执行文件 **
```bash
# 打包为可执行文件
pyinstaller -F -i asset\app_32x32.ico main.py
这里使用 -w 参数隐藏控制台窗口，但会导致程序运行时报错，故这里没有使用 -w参数。
# pyinstaller -F -w --upx-dir=dist\upx -i asset\app_32x32.ico main.py
```

## 🎨 界面设计

### 配色方案
- **背景色**：`#0a0e17`（深空黑）
- **强调色**：`#00d4ff`（霓虹青）
- **成功色**：`#00ffcc`（霓虹绿）
- **警告色**：`#ffcc00`（霓虹黄）

### 字体
- **主要字体**：Consolas（等宽字体，科幻风格）
- **标题**：18px, bold
- **按钮**：11px, bold
- **标签**：10px, bold
- **日志**：9px

## 📝 常见问题

### Q: 为什么看不到高清清晰度选项？
A: 需要使用登录后的 cookies 文件。请参考「Cookies 使用」部分。

### Q: 下载速度慢怎么办？
A: 可以尝试：
- 选择较低的清晰度
- 检查网络连接
- 调整超时设置

### Q: 下载失败怎么办？
A: 查看日志区域的错误信息，根据提示进行排查。常见原因：
- 网络连接问题
- 视频已被删除
- cookies 过期

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

### 开发步骤
1. Fork 本仓库
2. 创建特性分支
3. 提交更改
4. 推送到分支
5. 开启 Pull Request

## 📄 许可证

MIT License

## 🙏 致谢

- [you-get](https://github.com/soimort/you-get) - 强大的视频下载工具
- [tkinter](https://docs.python.org/3/library/tkinter.html) - Python 标准 GUI 库

---

**享受你的视频下载之旅！🚀**

# 多语言翻译器 (Multi-Language Translator)

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.6%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/platform-windows%20%7C%20linux%20%7C%20macos-lightgrey.svg)]()

这是一个支持中英日韩互译的桌面应用程序，使用Python和Tkinter开发。

<p align="center">
  <img src="screenshot.png" alt="翻译器界面截图" width="800">
</p>

## 功能特性 (Features)

- 🌍 支持中文、英文、日文、韩文之间的互译
- 🤖 自动检测源语言
- 🎨 美观的图形用户界面
- ⌨️ 支持快捷键操作
- 📋 一键复制翻译结果
- 🔁 语言交换功能
- 📦 轻量级，易于部署

## 语言支持 (Language Support)

- 中文 (zh-CN)
- 英文 (en)
- 日文 (ja)
- 韩文 (ko)

## 安装和运行 (Installation & Usage)

### 前置要求 (Prerequisites)

- Python 3.6 或更高版本
- Windows/Linux/macOS 操作系统

### 安装步骤 (Installation Steps)

1. 克隆或下载本项目：
   ```bash
   git clone https://github.com/your-username/translator.git
   cd translator
   ```

2. 安装依赖包：
   ```bash
   pip install -r requirements.txt
   ```

3. 运行程序：
   ```bash
   python main.py
   ```

### 快速开始 (Quick Start)

或者直接双击运行 `start.bat` 脚本（仅限Windows）。

## 使用说明 (Usage)

1. 在"源语言"下拉菜单中选择输入文本的语言，或选择"自动检测"
2. 在"目标语言"下拉菜单中选择要翻译成的语言
3. 在左侧文本框中输入要翻译的文本
4. 点击"翻译"按钮或按 `Ctrl+Enter` 进行翻译
5. 翻译结果将显示在右侧文本框中
6. 可以使用"复制结果"按钮将翻译结果复制到剪贴板

## 快捷键 (Keyboard Shortcuts)

- `Ctrl+Enter`: 翻译
- `Ctrl+A`: 全选文本（在输入框中）
- `⇄` 按钮: 交换源语言和目标语言

## 注意事项 (Notes)

- 程序需要联网才能使用翻译功能
- 免费翻译API可能有调用频率限制
- 本项目使用MyMemory翻译API，具有良好的稳定性和准确性

## 技术实现 (Technical Implementation)

- **GUI框架**: Tkinter (Python标准库)
- **翻译服务**: MyMemory API
- **语言检测**: 自定义语言检测算法
- **错误处理**: 完整的异常处理机制，包括SSL错误、连接错误和超时处理

## 贡献 (Contributing)

欢迎提交Issue和Pull Request来改进本项目。

1. Fork 本仓库
2. 创建您的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个Pull Request

## 许可证 (License)

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 联系方式 (Contact)

如果您有任何问题或建议，请通过以下方式联系：

- 创建Issue: [https://github.com/your-username/translator/issues](https://github.com/your-username/translator/issues)

## 致谢 (Acknowledgements)

- [MyMemory Translate API](https://mymemory.translated.net/)
- Tkinter GUI库
- Python requests库

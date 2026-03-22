# easy-video2text

一个简单的命令行工具：给你一个视频网站链接（比如 B 站），用本地 Whisper 模型帮你转成纯文字。

## 功能概览（v0.1）

- 输入：B 站等网页视频链接
- 处理：
  - 使用 `yt-dlp` 下载音频
  - 使用本地开源 `openai-whisper` 模型转写
- 输出：
  - 终端直接打印完整文字稿，或
  - 保存到指定的 `.txt` 文件

## 安装依赖

确保你有 Python 3.9+。

```bash
pip install yt-dlp openai-whisper
```

（以后可以通过 `pip install easy-video2text` 安装，这里先本地开发为主。）

## 使用示例

在项目根目录下运行：

```bash
python cli.py "https://www.bilibili.com/video/xxxx" -o out.txt
```

或者等你安装成命令行工具之后：

```bash
easy-video2text "https://www.bilibili.com/video/xxxx" -o out.txt
```

- 不加 `-o` 时会直接在终端打印文字
- 未来会逐步加入小红书等其他平台的支持

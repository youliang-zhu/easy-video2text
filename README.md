# easy-video2text

<p align="center">
  <img src="https://img.shields.io/badge/status-experimental-blue" alt="status" />
  <img src="https://img.shields.io/badge/python-3.12%2B-brightgreen" alt="python" />
  <img src="https://img.shields.io/badge/license-MIT-yellow" alt="license" />
</p>

<p align="center">
  <b>From web video URL to plain text transcript, powered by local Whisper.</b><br/>
  <sub>Bilibili first · CLI first · No cloud API required.</sub>
</p>

<p align="center">
  <a href="#-中文说明">中文说明</a> ·
  <a href="#-english-overview">English Overview</a>
</p>

---

## 🇬🇧 English Overview

Easy Video2Text is a small command-line tool that takes a web video URL (currently focused on Bilibili) and produces a plain-text transcript using a local OpenAI Whisper model.

### Features

- Fetch audio from web video URLs (Bilibili via yt-dlp)
- Transcribe audio locally using `openai-whisper`
- Simple CLI interface with model / device selection
- Output to stdout or save to a text file

### Installation

#### Prerequisites

- Python 3.12+ (recommended)
- `ffmpeg` installed and available on your PATH

On Debian/Ubuntu:

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg
```

#### Install with pip (local dev)

From the project root:

```bash
pip install -e .
```

### Usage

After installation, from the project root you can run:

```bash
python cli.py "https://www.bilibili.com/video/BV1j7AFzQEuS" --output output.txt
```

Command-line options:

```text
usage: easy-video2text [-h] [--model MODEL] [--device DEVICE]
                       [--output OUTPUT]
                       url

Easy Video2Text - from web video URL (Bilibili, etc.) to plain text
transcript.

positional arguments:
  url                   Video page URL (e.g. Bilibili link)

options:
  -h, --help            show this help message and exit
  --model MODEL         Whisper model name (default: small)
  --device DEVICE       Device for Whisper (e.g. cuda, cpu)
  --output OUTPUT, -o OUTPUT
                        Save transcript to file
```

#### Examples

Transcribe a Bilibili video and print to stdout:

```bash
python cli.py "https://www.bilibili.com/video/BV1xx411c7mD"
```

Transcribe and save to file:

```bash
python cli.py "https://www.bilibili.com/video/BV1j7AFzQEuS" --output BV1j7AFzQEuS.txt
```

---

## 🇨🇳 中文说明

Easy Video2Text 是一个**命令行小工具**，可以把网页视频链接（目前主要支持 B 站）转换成**本地 Whisper 模型识别出的纯文字稿**。

### 特性

- 使用 `yt-dlp` 从 B 站等网页视频中抓取音频
- 使用本地 `openai-whisper` 模型转写音频
- 命令行参数简单清晰，可以选择模型和设备（CPU / CUDA）
- 支持输出到终端，或保存到 `.txt` 文件

### 安装

#### 环境依赖

- Python 3.12 及以上
- 已安装 `ffmpeg`，并且在系统 PATH 中可用

Debian/Ubuntu 示例：

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg
```

#### 本地开发安装

在项目根目录执行：

```bash
pip install -e .
```

### 使用示例

将 B 站视频转写并打印到终端：

```bash
python cli.py "https://www.bilibili.com/video/BV1xx411c7mD"
```

将转写结果保存到文件：

```bash
python cli.py "https://www.bilibili.com/video/BV1j7AFzQEuS" --output BV1j7AFzQEuS.txt
```

### 开发 & 贡献

- 克隆仓库后创建虚拟环境：

  ```bash
  python -m venv .venv
  source .venv/bin/activate
  pip install -e .
  ```

- 按 README 中的命令行示例跑一遍，确认能正常转写
- 欢迎通过 issue / PR 提出改进建议或直接贡献代码

更多细节见 [CONTRIBUTING.md](CONTRIBUTING.md) 和 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.


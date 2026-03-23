# easy-video2text

Easy Video2Text: turn web video URLs into plain text transcripts using local Whisper.

Easy Video2Text is a small command-line tool that takes a web video URL (currently focused on Bilibili) and produces a plain-text transcript using a local OpenAI Whisper model.

## Features

- Fetch audio from web video URLs (Bilibili via yt-dlp)
- Transcribe audio locally using `openai-whisper`
- Simple CLI interface with model/device selection
- Output to stdout or save to a text file

## Installation

### Prerequisites

- Python 3.12+ (recommended)
- `ffmpeg` installed and available on your PATH

On Debian/Ubuntu:

```bash
sudo apt-get update
sudo apt-get install -y ffmpeg
```

### Install with pip

From the project root (for local development):

```bash
pip install -e .
```

## Usage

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

### Examples

Transcribe a Bilibili video and print to stdout:

```bash
python cli.py "https://www.bilibili.com/video/BV1xx411c7mD"
```

Transcribe and save to file:

```bash
python cli.py "https://www.bilibili.com/video/BV1j7AFzQEuS" --output BV1j7AFzQEuS.txt
```

## Development

Clone the repository and create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

Run the CLI against test URLs as shown above.

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

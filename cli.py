import argparse

from openvid.openvid.core import transcribe_from_url


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="easy-video2text",
        description="Easy Video2Text - from web video URL (Bilibili, etc.) to plain text transcript.",
    )
    parser.add_argument("url", help="Video page URL (e.g. Bilibili link)")
    parser.add_argument("--model", default="small", help="Whisper model name (default: small)")
    parser.add_argument("--device", default=None, help="Device for Whisper (e.g. cuda, cpu)")
    parser.add_argument("--output", "-o", default=None, help="Save transcript to file")

    args = parser.parse_args()

    result = transcribe_from_url(
        args.url,
        whisper_model=args.model,
        device=args.device,
    )

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result.text)
        print(f"Transcript saved to {args.output}")
    else:
        print(result.text)


if __name__ == "__main__":
    main()

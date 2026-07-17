
from dotenv import load_dotenv
load_dotenv()

import argparse
from pipeline import run_pipeline


def main():
    parser = argparse.ArgumentParser(description="AI Video Intelligence Pipeline")
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "--model", default="base",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Whisper model size (default: base)"
    )
    args = parser.parse_args()
    run_pipeline(args.url, whisper_model=args.model)


if __name__ == "__main__":
    main()
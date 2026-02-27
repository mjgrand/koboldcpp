#!/usr/bin/env python3
"""Open a URL inside a desktop app window (instead of an external browser).

Usage:
  python embedded_webui.py --url http://127.0.0.1:5001
"""

from __future__ import annotations

import argparse
import sys
import webbrowser


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Open a local KoboldCpp web UI in a desktop window."
    )
    parser.add_argument(
        "--url",
        default="http://127.0.0.1:5001",
        help="URL of the running web UI (default: http://127.0.0.1:5001)",
    )
    parser.add_argument("--title", default="KoboldCpp", help="Window title")
    parser.add_argument("--width", type=int, default=1280, help="Window width")
    parser.add_argument("--height", type=int, default=900, help="Window height")
    return parser.parse_args()


def open_in_window(url: str, title: str, width: int, height: int) -> int:
    try:
        import webview  # pywebview
    except ImportError:
        print(
            "pywebview is not installed, opening in system browser instead.\n"
            "To open inside an app window install it with: pip install pywebview",
            file=sys.stderr,
        )
        webbrowser.open(url)
        return 1

    webview.create_window(title, url, width=width, height=height)
    webview.start()
    return 0


def main() -> int:
    args = parse_args()
    return open_in_window(args.url, args.title, args.width, args.height)


if __name__ == "__main__":
    raise SystemExit(main())

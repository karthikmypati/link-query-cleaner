"""Strip selected tracking parameter names from a list of links. Preserve repeated ordinary parameters, blank values and fragments. Links are parsed offline."""
import argparse
import json
import sys
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    drop = {field.casefold() for field in data["drop"]}
    out = []
    for link in data["links"]:
        url = urlsplit(link)
        params = parse_qsl(url.query, keep_blank_values=True)
        kept = [(k, v) for k, v in params if k.casefold() not in drop]
        out.append(url._replace(query=urlencode(kept)).geturl())
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()

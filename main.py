"""Command-line entry point."""

import argparse
import sys

from src.input_validator import load_domains
from src.mx_checker import MxResult, check_domains
from src.report_generator import write_report


def main(argv: list[str] | None = None) -> int:
    """Filter a domain list to those with Outlook-related MX records."""
    parser = argparse.ArgumentParser(description="Outlook MX domain filter")
    parser.add_argument("input", help="text file with one domain per line")
    parser.add_argument("-o", "--output", default="reports/filtered_outlook_domains.csv")
    parser.add_argument("--all", action="store_true", help="report every domain")
    args = parser.parse_args(argv)
    try:
        domains, invalid = load_domains(args.input)
        if not domains and not invalid:
            raise ValueError("The input file has no domains.")
        results = check_domains(domains)
        matched = [r for r in results if r.status == "outlook"]
        rows = results + [MxResult(v, "invalid") for v in invalid] if args.all else matched
        write_report(rows, args.output)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    failed = sum(r.status in ("timeout", "error") for r in results)
    print(f"Checked: {len(domains)} | Matched: {len(matched)} | "
          f"Invalid: {len(invalid)} | Lookup failures: {failed}")
    print(f"Saved to {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

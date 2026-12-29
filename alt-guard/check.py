import sys
from pathlib import Path
from html.parser import HTMLParser


class AltGuardParser(HTMLParser):

    def __init__(self, filename):
        super().__init__()
        self.filename = filename
        self.errors = []

    def handle_starttag(self, tag, attrs):

        if tag.lower() != "img":
            return

        attributes = dict(attrs)

        # Check whether alt is missing.
        if "alt" not in attributes:

            line, column = self.getpos()

            self.errors.append({
                "file": self.filename,
                "line": line,
                "column": column,
                "message": "Image is missing alt text."
            })

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


def scan_html_files(directory):

    directory = Path(directory)

    html_files = list(directory.rglob("*.html"))
    html_files += list(directory.rglob("*.htm"))

    all_errors = []

    for file in html_files:

        try:
            content = file.read_text(
                encoding="utf-8"
            )

            parser = AltGuardParser(str(file))
            parser.feed(content)
            parser.close()

            all_errors.extend(parser.errors)

        except (OSError, UnicodeError) as error:
            print(f"Could not read {file}: {error}")
            return None

    return html_files, all_errors


def main():

    target = sys.argv[1] if len(sys.argv) > 1 else "site"

    result = scan_html_files(target)

    if result is None:
        return 2

    html_files, errors = result

    if not html_files:
        print("ERROR: No HTML files found.")
        return 2

    print("\nALTGUARD ACCESSIBILITY REPORT")
    print("--------------------------------")

    print(f"HTML files scanned: {len(html_files)}")

    if errors:

        print(f"\nIssues found: {len(errors)}\n")

        for error in errors:

            print(
                f"{error['file']}:{error['line']}"
            )

            print(
                f"  ERROR: {error['message']}"
            )

            print(
                '  FIX: Add meaningful alt text, '
                'or alt="" for a decorative image.\n'
            )

        print("ALTGUARD CHECK FAILED.")
        return 1

    print("\nNo missing alt attributes found.")
    print("ALTGUARD CHECK PASSED.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
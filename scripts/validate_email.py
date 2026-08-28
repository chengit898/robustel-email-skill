#!/usr/bin/env python3
"""Validate generated full-email HTML or insert-ready email fragments."""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


PLACEHOLDER_RE = re.compile(r"\{\{\s*[A-Z0-9_]+\s*\}\}")


class EmailParser(HTMLParser):
    def __init__(self, allow_placeholders: bool) -> None:
        super().__init__(convert_charrefs=True)
        self.allow_placeholders = allow_placeholders
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {name.lower(): value for name, value in attrs}
        line, _ = self.getpos()

        if tag in {"script", "form", "iframe"}:
            self.errors.append(f"line {line}: <{tag}> is not allowed in email HTML")

        if tag == "a":
            href = (attr_map.get("href") or "").strip()
            if not href:
                self.errors.append(f"line {line}: link is missing href")
            elif href == "#" or href.lower().startswith("javascript:"):
                self.errors.append(f"line {line}: invalid email link: {href}")
            elif PLACEHOLDER_RE.fullmatch(href) and self.allow_placeholders:
                pass

        if tag == "img":
            src = (attr_map.get("src") or "").strip()
            if not src:
                self.errors.append(f"line {line}: image is missing src")
            if "alt" not in attr_map:
                self.errors.append(f"line {line}: image is missing alt attribute")


def detect_mode(text: str) -> str:
    if re.search(r"<!doctype\s+html|<html\b|<body\b", text, re.IGNORECASE):
        return "full"
    return "fragment"


def validate(text: str, mode: str, allow_placeholders: bool) -> list[str]:
    errors: list[str] = []

    if not allow_placeholders:
        unresolved = sorted(set(PLACEHOLDER_RE.findall(text)))
        if unresolved:
            errors.append("unresolved placeholders: " + ", ".join(unresolved))

    if mode == "fragment":
        forbidden = ["doctype", "html", "head", "body", "title", "meta"]
        for tag in forbidden:
            pattern = r"<!doctype\b" if tag == "doctype" else rf"<{tag}\b"
            if re.search(pattern, text, re.IGNORECASE):
                errors.append(f"fragment must not include <{tag}>")
    else:
        required_patterns = {
            "doctype": r"<!doctype\s+html",
            "html": r"<html\b",
            "head": r"<head\b",
            "body": r"<body\b",
            "title": r"<title\b",
        }
        for label, pattern in required_patterns.items():
            if not re.search(pattern, text, re.IGNORECASE):
                errors.append(f"full email is missing {label}")

    parser = EmailParser(allow_placeholders)
    try:
        parser.feed(text)
        parser.close()
    except Exception as exc:  # HTMLParser is lenient; surface unexpected failures.
        errors.append(f"HTML parser error: {exc}")
    errors.extend(parser.errors)
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html_file", type=Path)
    parser.add_argument("--mode", choices=("auto", "full", "fragment"), default="auto")
    parser.add_argument("--allow-placeholders", action="store_true")
    args = parser.parse_args()

    text = args.html_file.read_text(encoding="utf-8")
    mode = detect_mode(text) if args.mode == "auto" else args.mode
    errors = validate(text, mode, args.allow_placeholders)

    if errors:
        print(f"FAIL: {args.html_file} ({mode})")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"PASS: {args.html_file} ({mode})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

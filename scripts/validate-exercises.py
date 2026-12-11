#!/usr/bin/env python3
"""Validate structure, HTML, and local asset references for all CSS exercises."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

CATEGORIES = (
    "animation",
    "flex",
    "foundations",
    "grid",
    "margin-and-padding",
)

HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
CSS_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)

# Match opening tags whose local references we validate.
HTML_TAG_RE = re.compile(r"<(img|link|script|a)\b([^>]*)>", re.IGNORECASE | re.DOTALL)
ATTR_RE = re.compile(
    r"""\b([a-zA-Z_:][-a-zA-Z0-9_:.]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+))""",
    re.DOTALL,
)
CSS_URL_RE = re.compile(
    r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^)\s"']+))\s*\)""",
    re.IGNORECASE,
)

# Schemeless external domain placeholders used in upstream TOP <a href> links
# (e.g. flex/03-flex-header-2/index.html uses <a href="google.com">).
# Intentionally narrow: does not match relative paths (./, ../, /) or web file
# extensions like .html, .css, .js, .png, .jpg, etc.
SCHEMELESS_DOMAIN_RE = re.compile(
    r"^[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|org|net|io|dev|edu|gov)(?:[/?#].*)?$",
    re.IGNORECASE,
)

TAG_REFERENCE_ATTR = {
    "img": "src",
    "link": "href",
    "script": "src",
    "a": "href",
}

REQUIRED_HTML_TAGS = ("html", "head", "body")


class StructureHTMLParser(HTMLParser):
    """HTMLParser subclass that verifies basic document structure."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.start_tags: set[str] = set()
        self.end_tags: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.start_tags.add(tag.lower())

    def handle_startendtag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        tag_lower = tag.lower()
        self.start_tags.add(tag_lower)
        self.end_tags.add(tag_lower)

    def handle_endtag(self, tag: str) -> None:
        self.end_tags.add(tag.lower())


def is_external_or_ignored_html_ref(tag: str, ref: str) -> bool:
    """Return True if an HTML attribute reference is non-local and should be skipped."""
    trimmed = ref.strip()
    lower = trimmed.lower()

    if lower.startswith(("http://", "https://", "//")):
        return True

    if tag in ("img", "link", "script"):
        if lower.startswith("data:"):
            return True
        if tag == "link" and lower.startswith("mailto:"):
            return True
        return False

    if tag == "a":
        if not trimmed or trimmed.startswith("#"):
            return True
        if lower.startswith(("mailto:", "tel:", "javascript:", "data:")):
            return True
        if SCHEMELESS_DOMAIN_RE.match(trimmed):
            return True
        return False

    return False


def is_external_or_ignored_css_url(ref: str) -> bool:
    """Return True if a CSS url(...) reference is non-local and should be skipped."""
    trimmed = ref.strip()
    lower = trimmed.lower()
    return (
        not trimmed
        or trimmed.startswith("#")
        or lower.startswith(("http://", "https://", "//", "data:"))
    )


def resolve_local_path(exercise_dir: Path, ref: str) -> Path | None:
    """Decode and resolve a local relative reference against exercise_dir."""
    without_fragment = ref.strip().split("#", 1)[0]
    without_query = without_fragment.split("?", 1)[0]
    decoded = unquote(without_query).strip()
    if not decoded:
        return None
    return exercise_dir / decoded


def validate_html(exercise_dir: Path, rel_label: str) -> list[str]:
    """Parse index.html and verify required structure and local file references."""
    errors: list[str] = []
    index_path = exercise_dir / "index.html"
    if not index_path.is_file():
        return errors

    try:
        content = index_path.read_text(encoding="utf-8")
    except OSError as exc:
        return [f"{rel_label}: failed to read index.html: {exc}"]

    parser = StructureHTMLParser()
    try:
        parser.feed(content)
        parser.close()
    except Exception as exc:  # noqa: BLE001
        return [f"{rel_label}: malformed index.html ({exc})"]

    for req_tag in REQUIRED_HTML_TAGS:
        if req_tag not in parser.start_tags:
            errors.append(f"{rel_label}: index.html missing <{req_tag}> tag")
        elif req_tag not in parser.end_tags:
            errors.append(f"{rel_label}: index.html missing </{req_tag}> closing tag")

    stripped = HTML_COMMENT_RE.sub("", content)
    for tag_match in HTML_TAG_RE.finditer(stripped):
        tag = tag_match.group(1).lower()
        attrs_text = tag_match.group(2)
        target_attr = TAG_REFERENCE_ATTR[tag]

        for attr_match in ATTR_RE.finditer(attrs_text):
            attr_name = attr_match.group(1).lower()
            if attr_name != target_attr:
                continue
            ref = next(
                (group for group in attr_match.groups()[1:] if group is not None),
                "",
            )
            if is_external_or_ignored_html_ref(tag, ref):
                continue

            local_path = resolve_local_path(exercise_dir, ref)
            if local_path is None or not local_path.exists():
                errors.append(
                    f'{rel_label}: <{tag}> {target_attr}="{ref}" references missing file'
                )

    return errors


def validate_stylesheets(exercise_dir: Path, rel_label: str) -> list[str]:
    """Scan style.css / styles.css for local url(...) references."""
    errors: list[str] = []
    for name in ("style.css", "styles.css"):
        css_path = exercise_dir / name
        if not css_path.is_file():
            continue

        try:
            content = css_path.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"{rel_label}: failed to read {name}: {exc}")
            continue

        stripped = CSS_COMMENT_RE.sub("", content)
        for url_match in CSS_URL_RE.finditer(stripped):
            ref = next(
                (group for group in url_match.groups() if group is not None),
                "",
            )
            if is_external_or_ignored_css_url(ref):
                continue

            local_path = resolve_local_path(exercise_dir, ref)
            if local_path is None or not local_path.exists():
                errors.append(
                    f"{rel_label}: {name} url({ref}) references missing file"
                )

    return errors


def validate_exercise(exercise_dir: Path, repo_root: Path) -> list[str]:
    """Validate a single exercise directory and return a list of failure messages."""
    rel_label = exercise_dir.relative_to(repo_root).as_posix()
    errors: list[str] = []

    if not (exercise_dir / "index.html").is_file():
        errors.append(f"{rel_label}: missing required file index.html")
    if not (exercise_dir / "README.md").is_file():
        errors.append(f"{rel_label}: missing required file README.md")
    if not (
        (exercise_dir / "style.css").is_file()
        or (exercise_dir / "styles.css").is_file()
    ):
        errors.append(f"{rel_label}: missing required stylesheet style.css or styles.css")
    if not (exercise_dir / "solution" / "solution.html").is_file():
        errors.append(f"{rel_label}: missing required file solution/solution.html")
    if not (exercise_dir / "solution" / "solution.css").is_file():
        errors.append(f"{rel_label}: missing required file solution/solution.css")

    errors.extend(validate_html(exercise_dir, rel_label))
    errors.extend(validate_stylesheets(exercise_dir, rel_label))
    return errors


def discover_exercises(category_dir: Path) -> list[Path]:
    """Return sorted non-empty, non-hidden exercise subdirectories in category_dir."""
    exercises: list[Path] = []
    for entry in sorted(category_dir.iterdir(), key=lambda p: p.name):
        if entry.name.startswith(".") or not entry.is_dir():
            continue
        if any(entry.iterdir()):
            exercises.append(entry)
    return exercises


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    total_exercises = 0
    valid_exercises = 0
    category_errors: list[str] = []
    exercise_failures: dict[str, list[str]] = {}

    for category in CATEGORIES:
        category_dir = repo_root / category
        if not category_dir.is_dir():
            category_errors.append(f"Missing category directory: {category}")
            print(f"{category} (0): [MISSING DIRECTORY]")
            continue

        exercises = discover_exercises(category_dir)
        print(f"{category} ({len(exercises)}):")
        for exercise_dir in exercises:
            total_exercises += 1
            rel_label = exercise_dir.relative_to(repo_root).as_posix()
            errors = validate_exercise(exercise_dir, repo_root)
            if errors:
                exercise_failures[rel_label] = errors
                print(f"  - {exercise_dir.name} [FAIL]")
            else:
                valid_exercises += 1
                print(f"  - {exercise_dir.name}")

    if category_errors or exercise_failures:
        print("\nFailures:")
        for err in category_errors:
            print(f"  - {err}")
        for rel_label, errors in exercise_failures.items():
            print(f"  - {rel_label}:")
            for err in errors:
                print(f"      * {err}")

    print(f"\n{valid_exercises}/{total_exercises} exercises valid")
    if category_errors or exercise_failures or total_exercises == 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

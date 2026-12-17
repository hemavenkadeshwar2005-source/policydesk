"""Split policy markdown into heading-scoped, overlapping word chunks."""

import re

HEADING = re.compile(r"^##\s+(.+)$")


def split_sections(markdown: str) -> list[tuple[str, str]]:
    """Return (section_name, body_text) pairs for each ## section in markdown."""
    sections: list[tuple[str, str]] = []
    current = ""
    lines: list[str] = []

    def flush() -> None:
        body = " ".join(part.strip() for part in lines if part.strip()).strip()
        if body:
            sections.append((current or "Overview", body))

    for raw in markdown.splitlines():
        line = raw.strip()
        match = HEADING.match(line)
        if match:
            flush()
            current = match.group(1).strip()
            lines = []
        elif line.startswith("# ") and not current and not lines:
            # Skip a leading document title line before the first ## section.
            continue
        else:
            lines.append(line)
    flush()
    return sections


def split_words(text: str, max_words: int = 120, overlap: int = 20) -> list[str]:
    """Cut long text into windows that share a few words at the edges."""
    if overlap >= max_words:
        raise ValueError("overlap must be smaller than max_words")
    words = text.split()
    pieces: list[str] = []
    start = 0
    while start < len(words):
        pieces.append(" ".join(words[start : start + max_words]))
        if start + max_words >= len(words):
            break
        start += max_words - overlap
    return pieces


def chunk_document(markdown: str, max_words: int = 120) -> list[tuple[str, str]]:
    """Split a policy document into (section, chunk_text) pairs."""
    overlap = min(20, max(0, max_words // 6))
    return [
        (section, piece)
        for section, body in split_sections(markdown)
        for piece in split_words(body, max_words=max_words, overlap=overlap)
    ]

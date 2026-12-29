import re

from .numbers import needs_review, to_international

# "TEL:", "TEL;TYPE=CELL:", "item1.TEL;...:" followed by the number
TEL_LINE = re.compile(
    r"(?P<head>(?:[\w-]+\.)?TEL(?:;[^:]*)?:(?:tel:)?)(?P<number>[^\r\n]*)(?P<end>[\r\n]*)",
    re.IGNORECASE,
)

def process(lines: list[str]) -> tuple[list[str], list[tuple], list[tuple]]:
    """Return the new lines, the changes, and the numbers to review."""
    output, changes, review = [], [], []
    name = "(no name)"

    for line in lines:
        if line.upper().startswith("BEGIN:VCARD"):
            name = "(no name)"
        elif line.upper().startswith(("FN:", "FN;")):
            name = line.split(":", 1)[-1].strip()

        match = TEL_LINE.fullmatch(line)
        if match:
            old = match["number"]
            new = to_international(old)
            if new:
                changes.append((name, old, new))
                line = match["head"] + new + match["end"]
            elif needs_review(old):
                review.append((name, old))

        output.append(line)

    return output, changes, review

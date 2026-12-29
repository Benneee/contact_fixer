import re

# Nigerian mobile: 0, then 70/80/81/90/91, then 8 more digits (11 in total)
NG_MOBILE = re.compile(r"0(?:70|80|81|90|91)\d{8}")

def clean(raw: str) -> str:
    """Remove spaces, punctuation and invisible formatting characters."""
    return re.sub(
        r"[\s\-().\u200b-\u200f\u2010-\u2015\u202a-\u202e\u2066-\u2069]",
        "",
        raw,
    )


def to_international(number: str) -> str | None:
    """Return the +234 version, or None if the number shouldn't change."""
    digits = clean(number)
    if NG_MOBILE.fullmatch(digits):
        return "+234" + digits[1:]
    # +234 typed in front of a number that kept its leading 0
    if digits.startswith("+234") and NG_MOBILE.fullmatch(digits[4:]):
        return "+234" + digits[5:]
    return None

def needs_review(number: str) -> bool:
    """True for numbers that look unusual and should be checked by hand."""
    digits = clean(number)
    if digits.startswith("+"):
        return False
    if re.fullmatch(r"0[1-9]\d{8}", digits):  # French format
        return False
    return digits.startswith(("0", "234"))

"""One-line Yelp review of living with my human, written by the dog.

The household detail this review hangs on: a thunder vest bought for
storms, repurposed nightly against the owner's snoring.
"""

from pathlib import Path

REVIEW = (
    "★★★ He bought me a thunder vest for storms, then snores like a "
    "lawnmower beside me. I wear the vest to bed every night now. "
    "He sleeps through his own weather."
)

MAX_CHARS = 199


def check_review(text: str) -> None:
    if not text.strip():
        raise ValueError("review must not be blank")
    if text != text.strip():
        raise ValueError("review must not carry leading or trailing space")
    if "  " in text:
        raise ValueError("review must not contain doubled spaces")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("review must stay on one line")


def write_review(path: Path) -> None:
    check_review(REVIEW)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(REVIEW, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    if written != REVIEW:
        raise RuntimeError("read-back does not match the review")
    check_review(written)


def main() -> None:
    write_review(Path("/output/entry.txt"))
    print(REVIEW)


if __name__ == "__main__":
    main()

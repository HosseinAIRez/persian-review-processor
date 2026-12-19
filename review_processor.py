import os
from pathlib import Path


DEFAULT_MAX_LENGTH = 200

CHARACTER_MAP = str.maketrans({
    "ي": "ی",
    "ك": "ک",
})


def normalize_text(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Review must be a string")

    text = text.translate(CHARACTER_MAP)
    return " ".join(text.split())


def get_max_length() -> int:
    value = os.getenv(
        "MAX_REVIEW_LENGTH",
        str(DEFAULT_MAX_LENGTH)
    )

    try:
        max_length = int(value)
    except ValueError:
        raise ValueError("Invalid maximum review length")

    if max_length <= 0:
        raise ValueError("Maximum length must be positive")

    return max_length


def process_review(text: str) -> str:
    normalized = normalize_text(text)

    if not normalized:
        raise ValueError("Review cannot be empty")

    if len(normalized) > get_max_length():
        raise ValueError("Review exceeds maximum length")

    return normalized


def load_reviews(file_path: str | Path) -> list[str]:
    reviews = []

    with Path(file_path).open(
        mode="r",
        encoding="utf-8"
    ) as file:
        for line in file:
            if not line.strip():
                continue

            reviews.append(process_review(line))

    return reviews

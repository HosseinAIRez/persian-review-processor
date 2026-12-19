import os
import pytest
from review_processor import normalize_text, process_review, get_max_length, load_reviews

# testing that it can remove whitespaces
def test_normalize_text_one(create_salam):
    returned_normalized_text = normalize_text(create_salam)
    assert returned_normalized_text == "سلام"

@pytest.mark.smoke
# testing that it should remove the over length review
def test_process_review(monkeypatch, create_long_review):
    monkeypatch.setenv(
        "MAX_REVIEW_LENGTH", 
        "200"
        )
    with pytest.raises(ValueError) as exc_info:
        process_review(create_long_review)
    expected = "Review exceeds maximum length"
    assert expected in str(exc_info.value)

@pytest.mark.smoke
# testing that it should remove the arabic ك
def test_normalize_text_two(unnormalize_test):
    returned_normalized_text = normalize_text(unnormalize_test)
    assert returned_normalized_text == "باک خودرو پر است"


@pytest.mark.smoke
# now testing the valid and invalid scenarios in get_max_length()
# Valid configurations
@pytest.mark.parametrize("value, expected", [
    ("100", 100),
    ("500", 500),
])
def test_get_max_length_valid(monkeypatch, value, expected):
    monkeypatch.setenv("MAX_REVIEW_LENGTH", value)

    assert get_max_length() == expected


# Invalid configurations
@pytest.mark.parametrize("value, expected_error", [
    ("", "Invalid maximum review length"),
    ("abc", "Invalid maximum review length"),
    ("2.5", "Invalid maximum review length"),
    ("0", "Maximum length must be positive"),
    ("-10", "Maximum length must be positive"),
])
def test_get_max_length_invalid(monkeypatch, value, expected_error):
    monkeypatch.setenv("MAX_REVIEW_LENGTH", value)

    with pytest.raises(ValueError) as exc_info:
        get_max_length()

    assert expected_error in str(exc_info.value)


# Default configuration
def test_get_max_length_default(monkeypatch):
    monkeypatch.delenv("MAX_REVIEW_LENGTH", raising=False)

    assert get_max_length() == 200



# Configuration changes between calls
def test_get_max_length_dynamic(monkeypatch):
    monkeypatch.setenv("MAX_REVIEW_LENGTH", "100")
    assert get_max_length() == 100

    monkeypatch.setenv("MAX_REVIEW_LENGTH", "500")
    assert get_max_length() == 500



# Valid configurations
@pytest.mark.parametrize("review, expected", [
    ("abcd", "abcd"),
    ("abcde", "abcde"),  # Exactly at the maximum
    ("abcde    ", "abcde"),  # Exceeds maximum before normalization
])
def test_process_review_valid(monkeypatch, review, expected):
    monkeypatch.setenv("MAX_REVIEW_LENGTH", "5")

    result = process_review(review)

    assert result == expected

@pytest.mark.parametrize("review, expected_error", [
    ("", ValueError),
    ("     ", ValueError),  # Whitespace-only review
    (12345, TypeError),  # Non-string input
])
def test_process_review_invalid(review, expected_error):
    with pytest.raises(expected_error):
        process_review(review)



@pytest.mark.file_processing
# testing load_review()
def test_load_reviews_valid(tmp_path, monkeypatch):
    monkeypatch.setenv("MAX_REVIEW_LENGTH", "200")
    # Arrange
    file_path = tmp_path / "reviews.txt"
    # Act 
    reviews = "  غذا عالی بود  \n\n  ارسال سریع بود  "
    file_path.write_text(reviews, encoding="utf-8")

    result = load_reviews(file_path)
    # Assert
    assert result == [
        "غذا عالی بود",
        "ارسال سریع بود"
    ]


@pytest.mark.file_processing
def test_load_reviews_empty(tmp_path):
    # Arrange
    file_path = tmp_path / "review_2.txt"
    # Act 
    review = ""
    file_path.write_text(review, encoding="utf-8")

    result = load_reviews(file_path)
    # Assert
    assert result == []


@pytest.mark.file_processing
def test_load_reviews_missing(tmp_path):
    # Arrange
    file_path = tmp_path / "review_3.txt"

    # Act & Assert
    with pytest.raises(FileNotFoundError):
        load_reviews(file_path)


@pytest.mark.file_processing
# testing excessive long load_review()
def test_load_reviews_excessive_long(tmp_path, monkeypatch):
    monkeypatch.setenv("MAX_REVIEW_LENGTH", "200")
    # Arrange
    file_path = tmp_path / "reviews_4.txt"
    # Act 
    reviews = 20 * "غذا خیلی خوشمزه بود"
    file_path.write_text(reviews, encoding="utf-8")
    # Assert
    with pytest.raises(ValueError):
        load_reviews(file_path)

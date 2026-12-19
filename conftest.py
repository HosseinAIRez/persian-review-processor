import pytest

@pytest.fixture(scope="session")
def create_salam():
    return "  سلام  "

@pytest.fixture(scope="session")
def create_long_review():
    return "نصیرالدوله شاه غازی رستم، رستم شاه غازی یا رستم چهارم یکی از اسپهبدان شاخهٔ اسپهبدیه باوندیان طبرستان بود و معروف‌ترین اسپهبد این دوره از تاریخ باوندیان است. در قرن ششم هجری قمری، اسپهبدان باوندی حکومتی به مرکزیت شرق"


@pytest.fixture(scope="session")
def unnormalize_test():
    return "باك خودرو پر است"


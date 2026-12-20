import logging
from typing import Optional

from selenium import webdriver


_headless_chrome: Optional[webdriver.Chrome] = None

# Identify ourselves honestly instead of the default "HeadlessChrome" UA,
# which some sites (e.g. netkeiba) block.
USER_AGENT = (
    "Mozilla/5.0 (compatible; parimana; +https://github.com/watanabe-kf1983/parimana)"
)


def headless_chrome() -> webdriver.Chrome:
    global _headless_chrome
    if not _headless_chrome:
        logger = logging.getLogger("selenium")
        lev = logger.getEffectiveLevel()
        logger.setLevel(logging.DEBUG)

        _headless_chrome = create_headless_chrome()

        logger.setLevel(lev)

    return _headless_chrome


def create_headless_chrome() -> webdriver.Chrome:
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-agent={USER_AGENT}")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    return webdriver.Chrome(options=options)

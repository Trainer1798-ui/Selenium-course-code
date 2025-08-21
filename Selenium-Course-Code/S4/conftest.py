import pytest
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.firefox import GeckoDriverManager
from selenium import webdriver


@pytest.fixture(params=["firefox", "chrome"])
def driver(request):
    browser = request.param
    # browser = request.config.getoption("--browser")
    print(f"Creating {browser} driver")

    if browser == "chrome":
        my_driver = webdriver.Chrome()
    elif browser == "firefox":
        my_driver = webdriver.Firefox()
    else:
        raise TypeError(f"Expected 'chrome' or 'Firefox', but got {browser}")

    yield my_driver
    print(f"Closing {browser} driver")
    my_driver.quit()


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Browser to execute test: chrome or firefox",
    )

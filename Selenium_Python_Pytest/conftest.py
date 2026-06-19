import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from utils.logger import get_logger
from datetime import datetime

@pytest.fixture(scope="session")
def logger():
    """Global logger for all tests."""
    return get_logger("SeleniumPytestFramework")

@pytest.fixture
def browser(logger, request):
    """Setup Chrome WebDriver with teardown and screenshot on failure."""
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    driver.maximize_window()
    logger.info("Browser started")

    yield driver

    # Screenshot on failure
    if request.node.rep_call.failed:
        screenshots_dir = "screenshots"
        os.makedirs(screenshots_dir, exist_ok=True)
        file_name = os.path.join(screenshots_dir, f"{request.node.name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png")
        driver.save_screenshot(file_name)
        logger.error(f"Test failed. Screenshot saved to {file_name}")

    driver.quit()
    logger.info("Browser closed")

# Hook to capture test result for screenshot logic
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

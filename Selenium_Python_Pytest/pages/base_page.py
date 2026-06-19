from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException

class BasePage:
    """Base class for all page objects."""

    def __init__(self, driver, logger):
        self.driver = driver
        self.logger = logger

    def wait_for_element(self, locator, timeout=10):
        """Wait for element to be visible, ignoring stale element errors."""
        self.logger.info(f"Waiting for element: {locator}")
        try:
            return WebDriverWait(self.driver, timeout, ignored_exceptions=[StaleElementReferenceException]).until(
                EC.visibility_of_element_located(locator)
            )
        except TimeoutException:
            self.logger.error(f"Element {locator} not found within {timeout} seconds")
            raise AssertionError(f"Element {locator} not found within {timeout} seconds")

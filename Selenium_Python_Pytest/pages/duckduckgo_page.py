from selenium.webdriver.common.by import By
from .base_page import BasePage

class DuckDuckGoPage(BasePage):
    SEARCH_BOX = (By.NAME, "q")
    RESULTS = (By.ID, "links")

    def open(self):
        self.logger.info("Opening DuckDuckGo homepage")
        self.driver.get("https://google.com/")

    def search(self, query):
        self.logger.info(f"Searching for: {query}")
        search_box = self.wait_for_element(self.SEARCH_BOX)
        search_box.clear()
        search_box.send_keys(query)
        search_box.submit()

    def results_loaded(self):
        self.logger.info("Waiting for search results to load")
        self.wait_for_element(self.RESULTS)
        return "Selenium" in self.driver.page_source

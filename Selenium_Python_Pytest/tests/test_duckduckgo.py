from pages.duckduckgo_page import DuckDuckGoPage

def test_duckduckgo_search(browser, logger):
    """Verify DuckDuckGo search works."""
    page = DuckDuckGoPage(browser, logger)
    page.open()
    page.search("Selenium Python pytest")
    assert page.results_loaded(), "Search results did not load correctly"

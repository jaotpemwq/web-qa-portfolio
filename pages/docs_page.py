import re
from playwright.sync_api import Page, expect
class PythonDocsPage:
    """Page Object representing the Python 3 documentation site."""

    URL = "https://docs.python.org/3/"

    def __init__(self, page: Page) -> None:
        self.page = page
        self.search_input = page.get_by_role("searchbox").first

    def open(self) -> int:
        response = self.page.goto(self.URL, wait_until="domcontentloaded")
        return response.status if response else 0

    def search(self, query: str) -> None:
        self.search_input.fill(query)
        self.search_input.press("Enter")
        expect(self.page).to_have_url(re.compile(r"search\.html"))

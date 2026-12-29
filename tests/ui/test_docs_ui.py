import re
import pytest
from playwright.sync_api import Page, expect
from pages.docs_page import PythonDocsPage


def test_homepage_loads_without_console_errors(page: Page) -> None:
    console_errors: list[str] = []
    page.on(
        "console",
        lambda msg: console_errors.append(msg.text) if msg.type == "error" else None,
    )

    docs = PythonDocsPage(page)
    status = docs.open()

    assert status == 200
    expect(page).to_have_title(re.compile(r"Python", re.IGNORECASE))
    assert console_errors == [], f"Console errors found: {console_errors}"


@pytest.mark.parametrize("keyword", ["dict", "list"])
def test_search_with_valid_keyword(page: Page, keyword: str) -> None:
    docs = PythonDocsPage(page)
    docs.open()
    docs.search(keyword)

    expect(page.locator("ul.search li").first).to_be_visible(timeout=10000)


def test_search_with_nonexistent_term_shows_empty_message(page: Page) -> None:
    docs = PythonDocsPage(page)
    docs.open()
    docs.search("zzzznonexistentterm123")

    expect(page.locator("body")).to_contain_text(
        re.compile(r"did not match|no results|no documents", re.IGNORECASE),
        timeout=10000,
    )


def test_mobile_viewport_has_no_horizontal_overflow(page: Page) -> None:
    page.set_viewport_size({"width": 390, "height": 844})
    docs = PythonDocsPage(page)
    status = docs.open()

    assert status == 200
    no_overflow = page.evaluate(
        "document.documentElement.scrollWidth <= window.innerWidth"
    )
    assert no_overflow, "Horizontal overflow detected on mobile viewport (390px)."

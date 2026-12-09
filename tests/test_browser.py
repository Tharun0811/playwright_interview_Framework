from playwright.sync_api import expect
import pytest

@pytest.mark.smoke
def test_browser(page):
    expect(page).to_have_title("Swag Labs")
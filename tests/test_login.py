from playwright.sync_api import expect
from pages.login_page import LoginPage
import pytest


def test_successful_login(logged_in_user):
    expect(logged_in_user.locator(".title")).to_have_text("Products")


def test_invalid_login(page):
    login_page = LoginPage(page)
    login_page.login("Invalid_user", "Wrong_password")
    expect(login_page.get_error_message()).to_be_visible()
    expect(login_page.get_error_message()).to_have_text("Epic sadface: Username and password do not match any user in this service")


@pytest.mark.regression
@pytest.mark.parametrize("username, password, expected_message", [
    ("standard_user", 
     "secret_sauce", 
     "Products"
     ),
    ("standard_user", 
     "wrong_password", 
     "Epic sadface: Username and password do not match any user in this service"
     ),
    ("invalid_user",
     "wrong_password",
     "Epic sadface: Username and password do not match any user in this service"
     ),
    ( "",
      "",
      "Epic sadface: Username is required"
     )
])
def test_login_with_different_credentials(page, username, password, expected_message):
    login_page = LoginPage(page)
    login_page.login(username, password)
    if expected_message == "Products":
        expect(page.locator(".title")).to_have_text(expected_message)
    else:
        expect(login_page.get_error_message()).to_have_text(expected_message)
           

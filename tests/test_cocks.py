import pytest
from pages.subscribe_page import SubscribePage

def test_subscribe_email_valid(driver):
    page = SubscribePage(driver)
    page.open()
    page.enter_email("valid@example.com")
    assert page.is_submit_enabled() is True

def test_subscribe_email_invalid(driver):
    page = SubscribePage(driver)
    page.open()
    page.enter_email("invalid-email")
    assert page.is_submit_enabled() is False

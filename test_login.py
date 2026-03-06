import pytest
from playwright.sync_api import expect

class TestLogin:
    def test_successful_login(self, page):
        page.goto('https://the-internet.herokuapp.com/login')
        page.locator('#username').fill('tomsmith')
        page.locator('#password').fill('SuperSecretPassword!')
        page.get_by_role('button', name='Login').click()
        expect(page.get_by_text('You logged into a secure area!')).to_be_visible()

    def test_failed_login(self, page):
        page.goto('https://the-internet.herokuapp.com/login')
        page.locator('#username').fill('tomsmith')
        page.locator('#password').fill('wrongpassword')
        page.get_by_role('button', name='Login').click()
        expect(page.get_by_text('Your password is invalid!')).to_be_visible()
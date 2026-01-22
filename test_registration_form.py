import pytest
from playwright.sync_api import Page, expect
from validators import is_valid_username, is_valid_password, is_valid_credit_card, is_valid_phone

TEST_DATA = {
    'valid': {
        'username': 'kmilan123',
        'password': 'Test@1234',
        'credit_card': '4111111111111111',
        'phone': '(123) 456-7890' 
    },
    'invalid': {
        'short_username': 'user',
        'weak_password': 'weak',
        'missing_special': 'Test1234',
        'invalid_credit_card': '1234',
        'invalid_phone': '123',
        
    }
}

def fill_form(page: Page, **fields):
    page.goto("https://chulo-solutions.github.io/qa-internship/")
    page.wait_for_selector("form", state="visible")
    page.wait_for_load_state("networkidle")
    
    if 'username' in fields:
        page.fill('#username', str(fields['username']))
    if 'password' in fields:
        page.fill('#password', str(fields['password']))
    if 'credit_card' in fields:
        page.fill('#creditCard', str(fields['credit_card']))
    if 'phone' in fields:
        page.fill('#telephone', str(fields['phone']))

def submit_form(page: Page):
    page.click("button[type='submit']")
    
def test_valid_registration(page: Page):
    fill_form(page, **TEST_DATA['valid'])
    alert_occurred = False
    page.on("dialog", lambda dialog: globals().update(alert_occurred=True) or dialog.accept())

    page.click("button[type='submit']")
    

    page.wait_for_timeout(1000) 
    
    if not alert_occurred:
        print("User registered! (Reason: No error alerts were triggered)")
    else:
        print("Registration Failed: An error alert was detected.")
    
 

def test_invalid_username_short(page: Page):
    data = TEST_DATA['valid'].copy()
    data['username'] = TEST_DATA['invalid']['short_username']
    fill_form(page, **data)
    
    with page.expect_event('dialog') as dialog_info:
        page.click("button[type='submit']")
    
    dialog = dialog_info.value
    error_message = dialog.message.lower()
    dialog.accept()  
    
    assert "username" in error_message
    assert "5" in error_message
    assert "character" in error_message
    
def test_invalid_password_missing_special(page: Page):
    
    data = TEST_DATA['valid'].copy()
    data['password'] = TEST_DATA['invalid']['missing_special']
    fill_form(page, **data)
    
    with page.expect_event('dialog') as dialog_info:
        page.click("button[type='submit']")
    
    dialog = dialog_info.value
    error_message = dialog.message.lower()
    dialog.accept()
    
    assert "password" in error_message
    assert "special" in error_message or "symbol" in error_message
    assert "character" in error_message or "characters" in error_message

def test_invalid_credit_card(page: Page):
    data = TEST_DATA['valid'].copy()
    data['credit_card'] = TEST_DATA['invalid']['invalid_credit_card']
    fill_form(page, **data)
    
    with page.expect_event('dialog') as dialog_info:
        page.click("button[type='submit']")
    
    dialog = dialog_info.value
    error_message = dialog.message.lower()
    dialog.accept()
    
    assert "credit" in error_message or "card" in error_message
    assert "valid" in error_message or "invalid" in error_message

def test_phone_validation(page: Page):
    data = TEST_DATA['valid'].copy()
    data['phone'] = TEST_DATA['invalid'].get('invalid_phone', '123')
    fill_form(page, **data)
    
    with page.expect_event('dialog') as dialog_info:
        page.click("button[type='submit']")
    
    dialog = dialog_info.value
    error_message = dialog.message.lower()
    dialog.accept()
    
    assert "phone" in error_message or "number" in error_message
    assert "valid" in error_message or "invalid" in error_message
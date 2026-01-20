from validators import is_valid_username,is_valid_password,is_valid_credit_card,is_valid_phone

def test_registration_with_valid_data(page):

    page.goto("https://chulo-solutions.github.io/qa-internship/")
    page.fill("#username", "milan123")
    page.fill("#password", "Test@1234")
    page.fill("#creditCard", "4111111111111111")
    page.fill("#telephone", "(123) 456-7890")

    page.click("button[type='submit']")

def test_invalid_username_too_short(page):
                                 
    page.goto("https://chulo-solutions.github.io/qa-internship/")
    page.fill("#username", "mil") 
    page.fill("#password", "Test@1234")
    page.fill("#creditCard", "4111111111111111")
    page.fill("#telephone", "(123) 456-7890")

    page.click("button[type='submit']")


def test_invalid_password_missing_special_char(page):
    page.goto("https://chulo-solutions.github.io/qa-internship/")

    page.fill("#username", "milan123")
    page.fill("#password", "Test1234")  
    page.fill("#creditCard", "4111111111111111")
    page.fill("#telephone", "(123) 456-7890")

    page.click("button[type='submit']")


def test_invalid_credit_card(page):
    page.goto("https://chulo-solutions.github.io/qa-internship/")

    page.fill("#username", "milan123")
    page.fill("#password", "Test@1234")
    page.fill("#creditCard", "1234567890123456") 
    page.fill("#telephone", "(123) 456-7890")

    page.click("button[type='submit']")


def test_invalid_phone_number(page):
    page.goto("https://chulo-solutions.github.io/qa-internship/")

    page.fill("#username", "milan123")
    page.fill("#password", "Test@1234")
    page.fill("#creditCard", "4111111111111111")
    page.fill("#telephone", "9812345678") 

    page.click("button[type='submit']")

    

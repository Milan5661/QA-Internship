import pytest
from playwright.sync_api import Page, expect, BrowserContext, Browser, BrowserType

@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": False,
        "slow_mo": 700,
    }






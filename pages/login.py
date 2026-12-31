import time

from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

from pages.base import BasePage
from pages.components.header import Header
from pages.components.header import SortButton
from pages.components.header import SideMenuButton

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)
        self.sort = SortButton(driver)
        self.side = SideMenuButton(driver)

    # Locator
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "android.widget.TextView"),

                "username_input_filed": (AppiumBy.ACCESSIBILITY_ID, "Username input field"),
                "password_input_filed": (AppiumBy.ACCESSIBILITY_ID, "Password input field"),

                "login_button": (AppiumBy.ACCESSIBILITY_ID, "Login button"),

                "generic_error": (AppiumBy.ACCESSIBILITY_ID, "generic-error-message"),
                "username_empty": (AppiumBy.ACCESSIBILITY_ID, "Username-error-message"),
                "password_empty": (AppiumBy.ACCESSIBILITY_ID, "Password-error-message"),
            }

        elif self.platform == "ios":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),

                "username_input_filed": (AppiumBy.ACCESSIBILITY_ID, "Username input field"),
                "password_input_filed": (AppiumBy.ACCESSIBILITY_ID, "Password input field"),

                "login_button": (AppiumBy.ACCESSIBILITY_ID, "Login button"),
                
                "generic_error": (AppiumBy.ACCESSIBILITY_ID, "generic-error-message"),
                "username_empty": (AppiumBy.ACCESSIBILITY_ID, "Username-error-message"),
                "password_empty": (AppiumBy.ACCESSIBILITY_ID, "Password-error-message"),
            }
        return locators[name]

    def enter_login_page(self, name):
        self.header.click_side_menu()
        self.side.click_menu(name)

    def get_title_name(self):
        for attemp in range(3):
            try:
                container = self.wait.until(
                    EC.visibility_of_element_located(
                        self._get_locator("container")
                    )
                )
                
                title_name = container.find_element(
                    *self._get_locator("textview")
                )
        
                return title_name.text

            except StaleElementReferenceException:
                if attemp == 2:
                    raise

    def input_username(self, username):
        self.find_element(
            self._get_locator("username_input_filed")
        ).send_keys(username)

    def input_password(self, password):
        self.find_element(
            self._get_locator("password_input_filed")
        ).send_keys(password)

    def click_login(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("login_button")
            )
        ).click()

    def login(self, username, password):
        if self.platform == "ios":
            time.sleep(0.3)

        self.input_username(username)
        self.input_password(password)

        if self.platform == "ios":
            self.hide_keyboard()
            
        self.click_login()
        time.sleep(1)

    def get_error_message(self, target_name):
        if target_name == "not_match":
            error_msg = self.wait.until(
                EC.visibility_of_element_located(
                    self._get_locator("generic_error")
                )
            )
        else:
            error_msg = self.wait.until(
                EC.visibility_of_element_located(
                    self._get_locator(target_name)
                )
            )
        error_text = error_msg.find_element(
                *self._get_locator("textview")
        ).text
        
        return error_text
from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException

from pages.base import BasePage

class Header(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    # Locator
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "textview": (AppiumBy.CLASS_NAME, "android.widget.TextView"),

                "sort_button": (AppiumBy.ACCESSIBILITY_ID, "sort button"),
                "cart_badge": (AppiumBy.ACCESSIBILITY_ID, "cart badge"),
                "menu_button": (AppiumBy.ACCESSIBILITY_ID, "open menu"),
            }
        elif self.platform == "ios":
            locators = {
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),

                "sort_button": (AppiumBy.ACCESSIBILITY_ID, "sort button"),
                "catalog_button": (AppiumBy.ACCESSIBILITY_ID, "tab bar option catalog"),
                "cart_badge": (AppiumBy.ACCESSIBILITY_ID, "tab bar option cart"),
                "menu_button": (AppiumBy.ACCESSIBILITY_ID, "tab bar option menu"),
            }

        return locators[name]

    # Action
    def click_sort_button(self):
        sort_btn = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(
                self._get_locator("sort_button")
            )
        )
        sort_btn.click()

    def click_cart_badge(self):
        for attemp in range(3):
            try:
                cart_badge = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable(
                        self._get_locator("cart_badge")
                    )
                )
            except StaleElementReferenceException:
                if attemp == 2:
                    raise
                
        cart_badge.click()

    def find_catalog_button(self):
        locator = self._get_locator("catalog_button")

        for attempt in range(3):
            try:
                return self.wait.until(
                    EC.presence_of_element_located(locator)
                )
            except TimeoutException:
                if attempt == 2:
                    raise

    def click_catalog_button(self):
        cart_badge = WebDriverWait(self.driver, 10).until(
                    EC.element_to_be_clickable(
                        self._get_locator("catalog_button")
                    )
                )
        cart_badge.click()

    def find_side_menu_button(self):
        locator = self._get_locator("menu_button")

        for attempt in range(3):
            try:
                return self.wait.until(
                    EC.presence_of_element_located(locator)
                )
            except TimeoutException:
                if attempt == 2:
                    raise

    def click_side_menu(self):
        locator = self._get_locator("menu_button")

        for attempt in range(3):
            try:
                element = self.wait.until(
                    EC.element_to_be_clickable(locator)
                )
                element.click()
                return

            except StaleElementReferenceException:
                if attempt == 2:
                    raise

    def get_cart_count(self):
        for attemp in range(3):
            try:
                if self.platform == "android":
                    badge = self.wait.until(
                        EC.presence_of_element_located(
                            self._get_locator("cart_badge")
                        )
                    )
                    cart_count = badge.find_element(
                        *self._get_locator("textview")
                    )
                    
                    return cart_count.text

                elif self.platform == "ios":
                    badge = self.wait.until(
                        EC.element_to_be_clickable(
                            self._get_locator("cart_badge")
                        )
                    )
                    cart_count = badge.get_attribute("label")

                    return cart_count

            except StaleElementReferenceException:
                if attemp == 2:
                    raise

class SortButton(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
    
    # Locator
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "name_asc": (AppiumBy.ACCESSIBILITY_ID, "nameAsc"),
                "name_desc": (AppiumBy.ACCESSIBILITY_ID, "nameDesc"),

                "price_asc": (AppiumBy.ACCESSIBILITY_ID, "priceAsc"),
                "price_desc": (AppiumBy.ACCESSIBILITY_ID, "priceDesc"),
            }

        elif self.platform == "ios":
            locators = {
                "name_asc": (AppiumBy.ACCESSIBILITY_ID, "nameAsc"),
                "name_desc": (AppiumBy.ACCESSIBILITY_ID, "nameDesc"),
                
                "price_asc": (AppiumBy.ACCESSIBILITY_ID, "priceAsc"),
                "price_desc": (AppiumBy.ACCESSIBILITY_ID, "priceDesc"),
            }

        return locators[name]

    # Action
    def find_sort_button(self, button_name):
        element = self.find_element(self._get_locator(button_name))
        print(f"[DEBUG] {button_name}: {element is not None}")

        return element

    def click_name_asc(self):
        self.click(self._get_locator("name_asc"))

    def click_name_desc(self):
        self.click(self._get_locator("name_desc"))

    def click_price_asc(self):
        self.click(self._get_locator("price_asc"))

    def click_price_desc(self):
        self.click(self._get_locator("price_desc"))

class SideMenuButton(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    # Locator
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "menu_catalog": (AppiumBy.ACCESSIBILITY_ID, "menu item catalog"),
                "menu_webview": (AppiumBy.ACCESSIBILITY_ID, "menu item webview"),
                "menu_qr_scan": (AppiumBy.ACCESSIBILITY_ID, "menu item qr code scanner"),
                "menu_geo_location": (AppiumBy.ACCESSIBILITY_ID, "menu item geo location"),
                "menu_drawing": (AppiumBy.ACCESSIBILITY_ID, "menu item drawing"),
                "menu_about": (AppiumBy.ACCESSIBILITY_ID, "menu item about"),
                "menu_reset_app_state": (AppiumBy.ACCESSIBILITY_ID, "menu item reset app"),
                "menu_biometric": (AppiumBy.ACCESSIBILITY_ID, "menu item biometrics"),
                "menu_login": (AppiumBy.ACCESSIBILITY_ID, "menu item log in"),
                "menu_logout": (AppiumBy.ACCESSIBILITY_ID, "menu item log out"),
                "menu_api_calls": (AppiumBy.ACCESSIBILITY_ID, "menu item api calls"),
                "menu_sauce_bot_video": (AppiumBy.ACCESSIBILITY_ID, "menu item sauce bot video"),
            }

        elif self.platform == "ios":
            locators = {
                "menu_close": (AppiumBy.ACCESSIBILITY_ID, "close menu"),
                "menu_webview": (AppiumBy.ACCESSIBILITY_ID, "menu item webview"),
                "menu_qr_scan": (AppiumBy.ACCESSIBILITY_ID, "menu item qr code scanner"),
                "menu_geo_location": (AppiumBy.ACCESSIBILITY_ID, "menu item geo location"),
                "menu_drawing": (AppiumBy.ACCESSIBILITY_ID, "menu item drawing"),
                "menu_about": (AppiumBy.ACCESSIBILITY_ID, "menu item about"),
                "menu_reset_app_state": (AppiumBy.ACCESSIBILITY_ID, "menu item reset app"),
                "menu_biometric": (AppiumBy.ACCESSIBILITY_ID, "menu item biometrics"),
                "menu_login": (AppiumBy.ACCESSIBILITY_ID, "menu item log in"),
                "menu_logout": (AppiumBy.ACCESSIBILITY_ID, "menu item log out"),
                "menu_api_calls": (AppiumBy.ACCESSIBILITY_ID, "menu item api calls"),
                "menu_sauce_bot_video": (AppiumBy.ACCESSIBILITY_ID, "menu item sauce bot video"),
            }

        return locators[name]

    # Action

    def find_side_buttons(self, button_name):
        element = self.find_element(self._get_locator(button_name))
        print(f"[DEBUG] {button_name}: {element is not None}")

        return element
    
    def click_menu(self, names):
        locator = self._get_locator(names)

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.click()

    def click_close_menu(self):
        element = self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("menu_close")
            )
        )

        element.click()
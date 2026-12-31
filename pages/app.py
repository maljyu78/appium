import time

from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, StaleElementReferenceException

from pages.base import BasePage
from pages.product_detail import ProductDetailPage
from pages.cart import CartPage
from pages.components.header import Header
from pages.components.header import SortButton
from pages.components.header import SideMenuButton
from pages.components.permission_dialog import PermissionDialog

class AppPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)
        self.sort = SortButton(driver)
        self.side = SideMenuButton(driver)
        self.permission = PermissionDialog(driver)
        self.detail = ProductDetailPage(driver)
        self.cart = CartPage(driver)

    # Locator
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "android.widget.TextView"),
            }

        elif self.platform == "ios":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),
            }
        return locators[name]

    # Action
    def open_side_menu(self):
        self.header.click_side_menu()

    def check_side_menu(self, button_names):
        if self.platform == "android":
            element = self.side.find_side_buttons(
                button_names["locator_name"]
            )

        elif self.platform == "ios":
            if button_names["name"] == "Catalog":
                self.side.click_close_menu()

                element = self.header.find_catalog_button()
                is_visible = element.is_displayed()

                self.open_side_menu()

                return is_visible
            
            else:
                element = self.side.find_side_buttons(
                button_names["locator_name"]
            )
        return element.is_displayed()

    def click_menu(self, names):
        if self.platform == "android":
            self.side.click_menu(names)

        elif self.platform == "ios":
            if names == "menu_catalog":
                self.side.click_close_menu()
                if self.cart.get_title_name() == "My Cart" or "No Items":
                    self.cart.go_back()
                time.sleep(0.5)

                if self.detail.is_in_detail_page() is True:
                    self.detail.go_back()

                self.header.click_cart_badge()
                self.header.click_catalog_button()

            else:
                self.side.click_menu(names)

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

            except TimeoutException:
                self.find_target_element(
                    direction="up",
                    max_scrolls=3,
                    parent_locator=self._get_locator("container")
                )

    def permission_message_is_displayed(self):
        return self.permission.get_permission_message_status()

    def click_allow_button(self):
        self.permission.allow_permission()

        if self.platform == "ios":
            for _ in range(3):
                if self.permission_message_is_displayed():
                    self.permission.allow_permission()
                else:
                    break
            

    def google_message_is_displayed(self):
        return self.permission.get_google_message_status()

    def alert_message_is_displayed(self):
        return self.permission.get_alert_message_status()

    def click_agree_button(self):
        self.permission.click_agree_button()

    def close_menu(self):
        if self.platform == "android":
            self.go_back()

        if self.platform == "ios":
            self.side.click_close_menu()

    def find_cart_badge(self):
        self.header.find_side_menu_button()

    def click_cart_badge(self):
        self.header.click_cart_badge()

    def check_cart_count(self):
        if self.platform == "android":
            try:
                cart_count = int(self.header.get_cart_count())
                if cart_count >= 1:
                    return True
            except NoSuchElementException:
                return False

        elif self.platform == "ios":
            cart_count = int(self.header.get_cart_count())
            if cart_count >= 1:
                return True

            if cart_count == 0:
                return False
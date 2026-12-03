from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException

from pages.base import BasePage
from pages.components.header import Header
from pages.components.header import SortButton
from pages.components.header import SideMenuButton

class CartPage(BasePage):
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

                "product_cards": (AppiumBy.ACCESSIBILITY_ID, "product row"),
                "product_label": (AppiumBy.ACCESSIBILITY_ID, "product label"),

                "black_circle": (AppiumBy.ACCESSIBILITY_ID, "black circle"),
                "gray_circle": (AppiumBy.ACCESSIBILITY_ID, "gray circle"),
                "blue_circle": (AppiumBy.ACCESSIBILITY_ID, "blue circle"),
                "red_circle": (AppiumBy.ACCESSIBILITY_ID, "red circle"),

                "counter_amount": (AppiumBy.ACCESSIBILITY_ID, "counter amount"),
            }

        elif self.platform == "ios":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),

                "product_cards": (AppiumBy.ACCESSIBILITY_ID, "product row"),
                "product_label": (AppiumBy.ACCESSIBILITY_ID, "product label"),

                "black_circle": (AppiumBy.ACCESSIBILITY_ID, "black circle"),
                "gray_circle": (AppiumBy.ACCESSIBILITY_ID, "gray circle"),
                "blue_circle": (AppiumBy.ACCESSIBILITY_ID, "blue circle"),
                "red_circle": (AppiumBy.ACCESSIBILITY_ID, "red circle"),

                "counter_amount": (AppiumBy.ACCESSIBILITY_ID, "counter amount"),
            }
        return locators[name]
    
    # Action
    def get_title_name(self):
            container = self.wait.until(
                EC.visibility_of_element_located(
                    self._get_locator("container")
                )
            )
            
            title_name = container.find_element(
                *self._get_locator("textview")
            )
    
            return title_name.text

    def get_product_info(self, product_name, color):
        max_scrolls = 15
        scroll_count = 0

        while True:
            self.wait.until(
                EC.presence_of_all_elements_located(
                    self._get_locator("product_cards")
                )
            )

            cards = self.driver.find_elements(
                *self._get_locator("product_cards")
            )

            for card in cards:
                name_elements = card.find_elements(
                    *self._get_locator("product_label")
                )

                if not name_elements:
                    continue

                actual_name = name_elements[0].text.strip()

                if actual_name != product_name:
                    continue

                color_elements = card.find_elements(
                    *self._get_locator(f"{color}_circle")
                )

                if not color_elements:
                    continue

                actual_color = color_elements[0].get_attribute(
                    "content-desc"
                )

                if actual_color != f"{color} circle":
                    continue

                quantity_container = card.find_elements(
                    *self._get_locator("counter_amount")
                )

                if not quantity_container:
                    continue

                actual_quantity = int(
                    card.find_element(
                        *self._get_locator("counter_amount")
                    ).find_element(
                        *self._get_locator("textview")
                    ).text
                )

                return actual_name, actual_color, actual_quantity

            if scroll_count >= max_scrolls:
                raise NoSuchElementException(
                    f"Product not found after {max_scrolls} scrolls: "
                    f"name={product_name}, color={color}"
                )

            self.scroll_down()
            scroll_count += 1

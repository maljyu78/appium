from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support import expected_conditions as EC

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
    def click_back(self):
        self.header.click_catalog_button()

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
        def target_conditions(card):
            name_elements = card.find_elements(
                *self._get_locator("product_label")
            )
    
            if not name_elements:
                return False
    
            actual_name = name_elements[0].text.strip()
    
            if actual_name != product_name:
                return False
    
            color_elements = card.find_elements(
                *self._get_locator(f"{color}_circle")
            )
    
            if not color_elements:
                return False
    
            if self.platform == "android":
                actual_color = color_elements[0].get_attribute("content-desc")
    
            if self.platform == "ios":
                actual_color = color_elements[0].get_attribute("name")
    
            return actual_color == f"{color} circle"
        
        card = self.find_target_element_three_child(
            direction="down",
            max_scrolls=10,
            parent_locator=self._get_locator("product_cards"),
            child_locator1=self._get_locator("product_label"),
            child_locator2=self._get_locator(f"{color}_circle"),
            child_locator3=self._get_locator("counter_amount"),
            additional_condition=target_conditions
            )

        actual_name = card.find_element(
            *self._get_locator("product_label")
        ).text.strip()

        if self.platform == "android":
            actual_color = card.find_element(
            *self._get_locator(f"{color}_circle")
            ).get_attribute("content-desc")

        elif self.platform == "ios":
            actual_color = card.find_element(
                *self._get_locator(f"{color}_circle")
            ).get_attribute("name")

        actual_quantity = int(
            card.find_element(
                *self._get_locator("counter_amount")
            ).find_element(
                *self._get_locator("textview")
            ).text
        )

        return actual_name, actual_color, actual_quantity
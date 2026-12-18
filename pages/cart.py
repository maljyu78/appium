import time

from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException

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
                "product_price": (AppiumBy.ACCESSIBILITY_ID, "product price"),

                "checkout_footer": (AppiumBy.ACCESSIBILITY_ID, "checkout footer"),
                "total_title": (AppiumBy.ACCESSIBILITY_ID, "Total:"),
                "total_price": (AppiumBy.ACCESSIBILITY_ID, "total price"),
                "total_amount": (AppiumBy.ACCESSIBILITY_ID, "total number"),

                "black_circle": (AppiumBy.ACCESSIBILITY_ID, "black circle"),
                "gray_circle": (AppiumBy.ACCESSIBILITY_ID, "gray circle"),
                "blue_circle": (AppiumBy.ACCESSIBILITY_ID, "blue circle"),
                "red_circle": (AppiumBy.ACCESSIBILITY_ID, "red circle"),

                "review_star1": (AppiumBy.ACCESSIBILITY_ID, "review star 1"),
                "review_star2": (AppiumBy.ACCESSIBILITY_ID, "review star 2"),
                "review_star3": (AppiumBy.ACCESSIBILITY_ID, "review star 3"),
                "review_star4": (AppiumBy.ACCESSIBILITY_ID, "review star 4"),
                "review_star5": (AppiumBy.ACCESSIBILITY_ID, "review star 5"),
                "close_modal_button": (AppiumBy.ACCESSIBILITY_ID, "Close Modal button"),

                "counter_amount": (AppiumBy.ACCESSIBILITY_ID, "counter amount"),

                "plus_button": (AppiumBy.ACCESSIBILITY_ID, "counter plus button"),
                "minus_button": (AppiumBy.ACCESSIBILITY_ID, "counter minus button"),
                "go_shopping_button": (AppiumBy.ACCESSIBILITY_ID, "Go Shopping button"),
                "remove_button": (AppiumBy.ACCESSIBILITY_ID, "remove item"),
                "check_out_button": (AppiumBy.ACCESSIBILITY_ID, "Proceed To Checkout button")
            }

        elif self.platform == "ios":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),

                "product_cards": (AppiumBy.ACCESSIBILITY_ID, "product row"),
                "product_label": (AppiumBy.ACCESSIBILITY_ID, "product label"),
                "product_price": (AppiumBy.ACCESSIBILITY_ID, "product price"),

                "total_title": (AppiumBy.ACCESSIBILITY_ID, "Total:"),
                "total_price": (AppiumBy.ACCESSIBILITY_ID, "total price"),
                "total_amount": (AppiumBy.ACCESSIBILITY_ID, "total number"),

                "black_circle": (AppiumBy.ACCESSIBILITY_ID, "black circle"),
                "gray_circle": (AppiumBy.ACCESSIBILITY_ID, "gray circle"),
                "blue_circle": (AppiumBy.ACCESSIBILITY_ID, "blue circle"),
                "red_circle": (AppiumBy.ACCESSIBILITY_ID, "red circle"),


                "review_star1": (AppiumBy.ACCESSIBILITY_ID, "review star 1"),
                "review_star2": (AppiumBy.ACCESSIBILITY_ID, "review star 2"),
                "review_star3": (AppiumBy.ACCESSIBILITY_ID, "review star 3"),
                "review_star4": (AppiumBy.ACCESSIBILITY_ID, "review star 4"),
                "review_star5": (AppiumBy.ACCESSIBILITY_ID, "review star 5"),
                "close_modal_button": (AppiumBy.ACCESSIBILITY_ID, "Close Modal button"),

                "counter_amount": (AppiumBy.ACCESSIBILITY_ID, "counter amount"),

                "plus_button": (AppiumBy.ACCESSIBILITY_ID, "counter plus button"),
                "minus_button": (AppiumBy.ACCESSIBILITY_ID, "counter minus button"),
                "go_shopping_button": (AppiumBy.ACCESSIBILITY_ID, "Go Shopping button"),
                "remove_button": (AppiumBy.ACCESSIBILITY_ID, "remove item"),
                "check_out_button": (AppiumBy.ACCESSIBILITY_ID, "Proceed To Checkout button")
            }
        return locators[name]
    
    # Action
    def click_back(self):
        self.header.click_catalog_button()

    def get_title_name(self):
        time.sleep(0.5)
        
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

    def click_go_shopping(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("go_shopping_button")
            )
        ).click()

    def click_plus_button(self, product_name):
        def target_conditions(card):
            name_elements = card.find_elements(
                *self._get_locator("product_label")
            )
    
            if not name_elements:
                return False
    
            actual_name = name_elements[0].text.strip()
    
            if actual_name != product_name:
                return False

            plus_button_elements = card.find_elements(
                *self._get_locator("plus_button")
            )

            if not plus_button_elements:
                return False
            
            return True
        card = self.find_target_element_one_child(
            direction= "down",
            max_scrolls= 5,
            parent_locator= self._get_locator("product_cards"),
            child_locator= self._get_locator("product_label"),
            additional_condition= target_conditions
        )

        plus_button = card.find_element(
            *self._get_locator("plus_button")
        )

        plus_button.click()

    def click_minus_button(self, product_name):
        def target_conditions(card):
            name_elements = card.find_elements(
                *self._get_locator("product_label")
            )
    
            if not name_elements:
                return False
    
            actual_name = name_elements[0].text.strip()
    
            if actual_name != product_name:
                return False

            minus_button_elements = card.find_elements(
                *self._get_locator("minus_button")
            )

            if not minus_button_elements:
                return False
            
            return True
        card = self.find_target_element_one_child(
            direction= "down",
            max_scrolls= 5,
            parent_locator= self._get_locator("product_cards"),
            child_locator= self._get_locator("product_label"),
            additional_condition= target_conditions
        )

        minus_button = card.find_element(
            *self._get_locator("minus_button")
        )

        minus_button.click()

    def click_remove_button(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("remove_button")
            )
        ).click()

    def click_check_out_button(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("check_out_button")
            )
        ).click()

    def click_review_star(self, product_name, star_number):
        def target_conditions(card):
            name_elements = card.find_elements(
                *self._get_locator("product_label")
            )
    
            if not name_elements:
                return False
    
            actual_name = name_elements[0].text.strip()
    
            if actual_name != product_name:
                return False

            minus_button_elements = card.find_elements(
                *self._get_locator("minus_button")
            )

            if not minus_button_elements:
                return False
            
            return True
        card = self.find_target_element_one_child(
            direction= "down",
            max_scrolls= 3,
            parent_locator= self._get_locator("product_cards"),
            child_locator= self._get_locator("product_label"),
            additional_condition= target_conditions
        )

        star = card.find_element(
            *self._get_locator(f"review_star{star_number}")
        )
        return star.is_displayed()
    
    def check_modal_button(self):
        try:
            self.wait.until(
                EC.visibility_of_element_located(
                    self._get_locator("close_modal_button")
                )
            )
            return True

        except TimeoutException:
            return False

    def click_close_modal(self):
        self.click(self._get_locator("close_modal_button"))

    def get_total_price(self):
        time.sleep(0.5)

        total_price = self.wait.until(
            EC.visibility_of_element_located(
                self._get_locator("total_price")
            )
        ).text.strip('$')

        return float(total_price)

    def get_quantity(self):
        time.sleep(0.5)

        counter_amount = self.wait.until(
            EC.visibility_of_element_located(
                self._get_locator("counter_amount")
            )
        )
        quantity = counter_amount.find_element(
            *self._get_locator("textview")
        ).text.strip()

        return int(quantity)

    def get_total_amount(self):
        amount = self.wait.until(
            EC.visibility_of_element_located(
                self._get_locator("total_amount")
            )
        )

        return amount.text

    def get_total_title(self):
        if self.platform == "android":
            footer = self.wait.until(
                EC.visibility_of_element_located(
                    self._get_locator("checkout_footer")
                )
            )

            title = footer.find_element(
                *self._get_locator("textview")
            ).text
        
        elif self.platform == "ios":
            title = self.wait.until(
                EC.visibility_of_element_located(
                    self._get_locator("total_title")
                )
            ).text

        return title
    
    def get_cart_badge_count(self):
        return self.header.get_cart_count()

    def get_product_info(self, direction, product_name, color):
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

            counter_amount_elements = card.find_elements(
                *self._get_locator("counter_amount")
            )

            if not counter_amount_elements:
                return False
    
            return actual_color == f"{color} circle"
        try:
            card = self.find_target_element_four_child(
                direction,
                max_scrolls=10,
                parent_locator=self._get_locator("product_cards"),
                child_locator1=self._get_locator("product_label"),
                child_locator2=self._get_locator(f"{color}_circle"),
                child_locator3=self._get_locator("counter_amount"),
                child_locator4=self._get_locator("product_price"),
                additional_condition=target_conditions
                )

            actual_name = card.find_element(
                *self._get_locator("product_label")
            ).text.strip()

            actual_price = card.find_element(
                *self._get_locator("product_price")
            ).text.strip("$")

            if self.platform == "android":
                actual_color = card.find_element(
                *self._get_locator(f"{color}_circle")
                ).get_attribute("content-desc")

            elif self.platform == "ios":
                actual_color = card.find_element(
                    *self._get_locator(f"{color}_circle")
                ).get_attribute("name")

            counter_amount = card.find_element(
                *self._get_locator("counter_amount")
            )

            actual_quantity = counter_amount.find_element(
                *self._get_locator("textview")
            ).text

            return actual_name, actual_price, actual_color, int(actual_quantity)

        except AttributeError:
            return None
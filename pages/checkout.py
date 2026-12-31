import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException

from pages.base import BasePage
from pages.product import ProductPage
from pages.product_detail import ProductDetailPage
from pages.cart import CartPage
from pages.login import LoginPage

from pages.components.header import Header
from pages.components.header import SortButton
from pages.components.header import SideMenuButton

class CheckOutPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)
        self.sort = SortButton(driver)
        self.side = SideMenuButton(driver)
        self.product = ProductPage(driver)
        self.detail = ProductDetailPage(driver)
        self.cart = CartPage(driver)
        self.login = LoginPage(driver)

    # Locator
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "android.widget.TextView"),
                "product_row": (AppiumBy.ACCESSIBILITY_ID, "product row"),
                "delivery_address_box": (AppiumBy.ACCESSIBILITY_ID, "checkout delivery address"),
                "payment_info_box": (AppiumBy.ACCESSIBILITY_ID, "checkout payment info"),
                "checkout_complete_screen": (AppiumBy.ACCESSIBILITY_ID, "checkout complete screen"),

                "product_label": (AppiumBy.ACCESSIBILITY_ID, "product label"),
                "product_price": (AppiumBy.ACCESSIBILITY_ID, "product price"),
                "total_price": (AppiumBy.ACCESSIBILITY_ID, "total price"),

                "black_circle": (AppiumBy.ACCESSIBILITY_ID, "black circle"),
                "gray_circle": (AppiumBy.ACCESSIBILITY_ID, "gray circle"),
                "blue_circle": (AppiumBy.ACCESSIBILITY_ID, "blue circle"),
                "red_circle": (AppiumBy.ACCESSIBILITY_ID, "red circle"),

                "full_name_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Full Name* input field"),
                "address_line1_input_field": (AppiumBy.ACCESSIBILITY_ID, "Address Line 1* input field"),
                "address_line2_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Address Line 2 input field"),
                "city_input_field" : (AppiumBy.ACCESSIBILITY_ID, "City* input field"),
                "state_region_input_field" : (AppiumBy.ACCESSIBILITY_ID, "State/Region input field"),
                "zip_code_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Zip Code* input field"),
                "country_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Country* input field"),

                "card_number_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Card Number* input field"),
                "expiration_date_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Expiration Date* input field"),
                "security_code_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Security Code* input field"),

                "full_name_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Full Name*-error-message"),
                "address_line1_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Address Line 1*-error-message"),
                "address_line2_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Address Line 2-error-message"),
                "city_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "City*-error-message"),
                "state_region_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "State/Region-error-message"),
                "zip_code_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Zip Code*-error-message"),
                "country_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Country*-error-message"),
                
                "card_number_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Card Number*-error-message"),
                "expiration_date_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Expiration Date*-error-message"),
                "security_code_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Security Code*-error-message"),

                "billing_check_box": (
                    AppiumBy.ACCESSIBILITY_ID,
                    "checkbox for My billing address is the same as my shipping address."
                    ),
                "payment_button": (AppiumBy.ACCESSIBILITY_ID, "To Payment button"),
                "review_order_button": (AppiumBy.ACCESSIBILITY_ID, "Review Order button"),
                "place_order_button": (AppiumBy.ACCESSIBILITY_ID, "Place Order button"),
                "continue_shopping_button": (AppiumBy.ACCESSIBILITY_ID, "Continue Shopping button"),

            }

        elif self.platform == "ios":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),
                "product_row": (AppiumBy.ACCESSIBILITY_ID, "product row"),
                "delivery_address_box": (AppiumBy.ACCESSIBILITY_ID, "checkout delivery address"),
                "payment_info_box": (AppiumBy.ACCESSIBILITY_ID, "checkout payment info"),
                "checkout_complete_screen": (AppiumBy.ACCESSIBILITY_ID, "checkout complete screen"),

                "product_label": (AppiumBy.ACCESSIBILITY_ID, "product label"),
                "product_price": (AppiumBy.ACCESSIBILITY_ID, "product price"),
                "total_price": (AppiumBy.ACCESSIBILITY_ID, "total price"),

                "black_circle": (AppiumBy.ACCESSIBILITY_ID, "black circle"),
                "gray_circle": (AppiumBy.ACCESSIBILITY_ID, "gray circle"),
                "blue_circle": (AppiumBy.ACCESSIBILITY_ID, "blue circle"),
                "red_circle": (AppiumBy.ACCESSIBILITY_ID, "red circle"),

                "full_name_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Full Name* input field"),
                "address_line1_input_field": (AppiumBy.ACCESSIBILITY_ID, "Address Line 1* input field"),
                "address_line2_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Address Line 2 input field"),
                "city_input_field" : (AppiumBy.ACCESSIBILITY_ID, "City* input field"),
                "state_region_input_field" : (AppiumBy.ACCESSIBILITY_ID, "State/Region input field"),
                "zip_code_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Zip Code* input field"),
                "country_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Country* input field"),

                "card_number_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Card Number* input field"),
                "expiration_date_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Expiration Date* input field"),
                "security_code_input_field" : (AppiumBy.ACCESSIBILITY_ID, "Security Code* input field"),

                "full_name_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Full Name*-error-message"),
                "address_line1_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Address Line 1*-error-message"),
                "address_line2_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Address Line 2-error-message"),
                "city_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "City*-error-message"),
                "state_region_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "State/Region-error-message"),
                "zip_code_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Zip Code*-error-message"),
                "country_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Country*-error-message"),
                
                "card_number_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Card Number*-error-message"),
                "expiration_date_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Expiration Date*-error-message"),
                "security_code_error_msg" : (AppiumBy.ACCESSIBILITY_ID, "Security Code*-error-message"),

                "billing_check_box": (
                    AppiumBy.ACCESSIBILITY_ID,
                    "checkbox for My billing address is the same as my shipping address."
                    ),
                "payment_button": (AppiumBy.ACCESSIBILITY_ID, "To Payment button"),
                "review_order_button": (AppiumBy.ACCESSIBILITY_ID, "Review Order button"),
                "place_order_button": (AppiumBy.ACCESSIBILITY_ID, "Place Order button"),
                "continue_shopping_button": (AppiumBy.ACCESSIBILITY_ID, "Continue Shopping button"),

            }
        return locators[name]

    # Actions

    def get_title_name(self):
        time.sleep(0.5)
        
        container = self.wait.until(
            EC.visibility_of_element_located(
                self._get_locator("container")
            )
        )
        
        title_name = container.find_element(
            *self._get_locator("textview")
        ).text

        return title_name

    def enter_checkout_page(self, name, menu_name, id, pw):
        self.login.enter_login_page(menu_name)
        self.login.login(id, pw)

        card = self.product.find_product_card(name)
        self.product.click_product(card)

        self.detail.click_add_cart()
        self.header.click_cart_badge()
        self.cart.click_check_out_button()
        time.sleep(0.3)

    def enter_checkout_page_before_login(self, name):
        card = self.product.find_product_card(name)
        self.product.click_product(card)

        self.detail.click_add_cart()
        self.header.click_cart_badge()
        self.cart.click_check_out_button()

    def find_edit_box(self, id):
        for _ in range(3):
            edit_box = self.find_target_element(
                direction="down",
                max_scrolls=5,
                parent_locator=self._get_locator(f"{id}_input_field"),
            )

            if edit_box is not None:
                return edit_box
            
            if self.platform == "ios":
                self.hide_keyboard()

    def find_error_msg(self, id):
        error_msg = self.find_target_element(
            direction="down",
            max_scrolls=5,
            parent_locator=self._get_locator(f"{id}_error_msg"),
        )
        return error_msg
    
    def is_displayed_info(self, id, target):
        self.find_edit_box(id)
        textview = self.driver.find_elements(
            *self._get_locator("textview")
        )

        for element in textview:
            if element.text == target:
                return element.is_displayed()

    def duplicate_element_count(self, id, target):
        self.find_edit_box(id)
        textviews = self.driver.find_elements(
            *self._get_locator("textview")
        )

        target_elements = [
            element for element in textviews
            if element.text.strip() == target
        ]

        return len(target_elements)
        
    def fill_information(self, id, info):
        try:
            self.find_edit_box(id).send_keys(info)

        except StaleElementReferenceException:
            self.find_edit_box(id).send_keys(info)

    def duplicate_fill_information(self, id, info):
        duplicate_box = self.driver.find_elements(
        *self._get_locator(f"{id}_input_field")
        )

        target_element = duplicate_box[-1]
        target_element.send_keys(info)

    def get_text_fill_box(self, id):
        if self.platform == "android":
            attribute = "text"
        elif self.platform == "ios":
            attribute = "value"

        input_field_text = self.find_element(
            self._get_locator(f"{id}_input_field")
        ).get_attribute(attribute)

        if id == "expiration_date":
            return input_field_text.replace("/", "")

        return input_field_text

    def get_error_msg(self, id, target):
        if self.platform == "android":
            attribute = "text"

        elif self.platform == "ios":
            attribute = "value"

        self.find_error_msg(id)
        container = self.find_element(
            self._get_locator(f"{target}_msg")
        )

        error_msg = container.find_element(
            *self._get_locator("textview")
        ).get_attribute(attribute)
        return error_msg

    def get_review_checkout_product_info(self, color):
        card = self.find_target_element_three_child(
            direction="down",
            max_scrolls=5,
            parent_locator=self._get_locator("product_row"),
            child_locator1=self._get_locator("product_label"),
            child_locator2=self._get_locator("product_price"),
            child_locator3=self._get_locator(f"{color}_circle")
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
            
        remove_words = [" ", "circle"]

        for word in remove_words:
            actual_color = actual_color.replace(word, "")

        return actual_name, actual_price, actual_color

    def get_delivery_information(self):
        actual_info = []
        if self.platform == "android":
            attribute = "text"

        elif self.platform == "ios":
            attribute = "value"

        delivery_box = self.find_target_element(
            direction="down",
            max_scrolls=3,
            parent_locator=self._get_locator("delivery_address_box")
        )

        information_list = delivery_box.find_elements(
            *self._get_locator("textview")
        )

        for information in information_list:
            actual_info.append(information.get_attribute(attribute))

        return actual_info

    def get_payment_method_information(self):
        actual_info = []
        if self.platform == "android":
            attribute = "text"
        elif self.platform == "ios":
            attribute = "value"

        payment_box = self.find_target_element(
            direction="down",
            max_scrolls=3,
            parent_locator=self._get_locator("payment_info_box")
        )

        information_list = payment_box.find_elements(
            *self._get_locator("textview")
        )

        for information in information_list:
            actual_info.append(information.get_attribute(attribute))

        return actual_info

    def get_total_price(self):
        return self.find_element(
            self._get_locator("total_price")
        ).text.strip('$')

    def get_complete_checkout_text(self):
        actual_texts = []
        if self.platform == "android":
            attribute = "text"

        elif self.platform == "ios":
            attribute = "value"
        complete_screen = self.find_target_element(
            direction="down",
            max_scrolls=3,
            parent_locator=self._get_locator("checkout_complete_screen")
        )

        actual_list = complete_screen.find_elements(
            *self._get_locator("textview")
        )

        for actual_text in actual_list:
            actual_texts.append(actual_text.get_attribute(attribute))

        return actual_texts

    def description_is_displayed(self, target):
        textview = self.driver.find_elements(
            *self._get_locator("textview")
        )

        for element in textview:
            if element.text == target:
                return element.is_displayed()
        
    def error_message_is_displayed(self, id):
        self.find_error_msg(id)
        return self.find_element(
            self._get_locator(f"{id}_error_msg")
        ).is_displayed()

    def click_payment_button(self):
        payment_button = self.find_element(
            self._get_locator("payment_button")
        )
        if self.platform == "ios":
            for _ in range(3):
                self.hide_keyboard()
                if payment_button.is_displayed():
                    break

        payment_button.click()

        time.sleep(0.3)

    def click_review_order_button(self):
        review_button = self.find_element(
            self._get_locator("review_order_button")
        )

        if self.platform == "android":
            review_button.click()

        elif self.platform == "ios":
            for _ in range(3):
                self.hide_keyboard()
    
                if review_button.is_displayed():
                    break

            review_button.click()

            if review_button.is_displayed():
                review_button.click()

        time.sleep(0.3)

    def click_billing_address_checkbox(self):
        if self.platform == "ios":
            self.hide_keyboard()

        self.find_element(
            self._get_locator("billing_check_box")
        ).click()

        time.sleep(0.3)

    def click_place_order_button(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("place_order_button")
            )
        ).click()

    def click_continue_shopping_button(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("continue_shopping_button")
            )
        ).click()


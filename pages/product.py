from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support import expected_conditions as EC

from pages.base import BasePage
from pages.components.header import Header
from pages.components.header import SortButton
from pages.components.header import SideMenuButton

class ProductPage(BasePage):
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
                "product_cards": (AppiumBy.ACCESSIBILITY_ID, "store item"),
                "product_names": (AppiumBy.ACCESSIBILITY_ID, "store item text"),
                "product_prices": (AppiumBy.ACCESSIBILITY_ID, "store item price"),
                "review_star1": (AppiumBy.ACCESSIBILITY_ID, "review star 1"),
                "review_star2": (AppiumBy.ACCESSIBILITY_ID, "review star 2"),
                "review_star3": (AppiumBy.ACCESSIBILITY_ID, "review star 3"),
                "review_star4": (AppiumBy.ACCESSIBILITY_ID, "review star 4"),
                "review_star5": (AppiumBy.ACCESSIBILITY_ID, "review star 5"),
                "close_modal_button": (AppiumBy.ACCESSIBILITY_ID, "Close Modal button"),
            }

        elif self.platform == "ios":
            locators = {
                "container": (AppiumBy.ACCESSIBILITY_ID, "container header"),
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),
                "product_cards": (AppiumBy.ACCESSIBILITY_ID, "store item"),
                "product_names": (AppiumBy.ACCESSIBILITY_ID, "store item text"),
                "product_prices": (AppiumBy.ACCESSIBILITY_ID, "store item price"),
                "review_star1": (AppiumBy.ACCESSIBILITY_ID, "review star 1"),
                "review_star2": (AppiumBy.ACCESSIBILITY_ID, "review star 2"),
                "review_star3": (AppiumBy.ACCESSIBILITY_ID, "review star 3"),
                "review_star4": (AppiumBy.ACCESSIBILITY_ID, "review star 4"),
                "review_star5": (AppiumBy.ACCESSIBILITY_ID, "review star 5"),
                "close_modal_button": (AppiumBy.ACCESSIBILITY_ID, "Close Modal button"),
            }
        return locators[name]

    # Action
    def catalog_displayed(self):
        caltalog_status = WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                self._get_locator("container")
            ) 
        )
        return caltalog_status.is_displayed()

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
    
    def find_product_card(self, product_name):
        max_scrolls = 10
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

            target_card = None

            for card in cards:
                name_elements = card.find_elements(
                    *self._get_locator("product_names")
                )

                if not name_elements:
                    continue

                name = name_elements[0].text.strip()

                if name == product_name:
                    target_card = card
                    break

            if target_card is not None:
                if self.platform == "android":
                    return target_card
                
                if self.platform == "ios":
                    if self._is_review_star_visible(target_card):
                        return target_card

            if scroll_count >= max_scrolls:
                raise NoSuchElementException(
                    f"Product not found after {max_scrolls} scrolls: "
                    f"{product_name}"
                )

            self.scroll_down()
            scroll_count += 1

    def _get_visible_product_names(self):
        cards = self.driver.find_elements(
            *self._get_locator("product_cards")
        )

        names = []

        for card in cards:
            name_elements = card.find_elements(
                *self._get_locator("product_names")
            )

            if name_elements:
                name = name_elements[0].text.strip()

                if name:
                    names.append(name)

        return names

    def get_all_products_info(self):
        products = []
        collected_names = set()

        self.wait.until(
            EC.presence_of_all_elements_located(
                self._get_locator("product_cards")
            )
        )

        while True:
            cards = self.driver.find_elements(
                *self._get_locator("product_cards")
            )

            for card in cards:
                product = self.get_product_info(card)
                name = product["name"]

                if name and name not in collected_names:
                    products.append(product)
                    collected_names.add(name)

            self.scroll_down()

            try:
                WebDriverWait(self.driver, 10).until(
                    lambda driver: any(
                        name not in collected_names
                        for name in self._get_visible_product_names()
                    )
                )

            except TimeoutException:
                break

        return products

    def get_product_info(self, card):
        names = card.find_elements(
            *self._get_locator("product_names")
        )
        prices = card.find_elements(
            *self._get_locator("product_prices")
        )

        return {
            "name": names[0].text.strip() if names else None,
            "price": prices[0].text.strip() if prices else None
        }

    def click_product(self, product_card):
        product_name = product_card.find_element(
            *self._get_locator("product_names")
        )
        product_name.click()
        
    def _is_review_star_visible(self, card, bottom_limit_ratio: float = 0.85) -> bool:
        star_elements = card.find_elements(*self._get_locator("review_star1"))
        if not star_elements:
            return False

        target_star = star_elements[0]
        if not target_star.is_displayed():
            return False

        screen_height = self.driver.get_window_size()["height"]
        loc = target_star.location
        size = target_star.size

        star_top = loc["y"]
        star_bottom = star_top + size["height"]

        return star_top >= int(screen_height * 0.1) and star_bottom <= int(
            screen_height * bottom_limit_ratio
        )

    def click_review_star(self, card, star_number):
        star = WebDriverWait(card, 10).until(
            EC.element_to_be_clickable(
                self._get_locator(f"review_star{star_number}")
            )
        )

        star.click()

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

    def click_sort_button(self):
        self.header.click_sort_button()

    def check_sort_menu(self, sort_button_names):
        element = self.sort.find_sort_button(sort_button_names)
        
        return element.is_displayed()
    
    def click_sort_menu_buttons(self, sort_button_names):
        self.click(self.sort._get_locator(sort_button_names))
        actual_products = self.get_all_products_info()
        return actual_products

    def open_side_menu(self):
        self.header.click_side_menu()

    def check_side_menu(self, button_names):
        if self.platform == "android":
            element = self.side.find_side_buttons(
                button_names["locator_name"]
            )

        if self.platform == "ios":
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

        if self.platform == "ios":
            if names == "menu_catalog":
                self.side.click_close_menu()
                self.header.click_cart_badge()
                self.header.click_catalog_button()

            else:
                self.side.click_menu(names)

    def find_cart_badge(self):
        self.header.find_side_menu_button()

    def click_cart_badge(self):
        self.header.click_cart_badge()

    def check_cart_count(self):
        return self.header.get_cart_count()
import time

from io import BytesIO
from PIL import Image, ImageChops
from pathlib import Path

from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.base import BasePage
from pages.components.header import Header

class ProductDetailPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.header = Header(driver)

    # Locators
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "textview": (AppiumBy.CLASS_NAME, "android.widget.TextView"),

                "product_detail_name": (
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiSelector().description("container header")'
                    '.childSelector(new UiSelector().className("android.widget.TextView"))'
                ),
                "product_detail_price": (AppiumBy.ACCESSIBILITY_ID, "product price"),
                "product_detail_des": (AppiumBy.ACCESSIBILITY_ID, "product description"),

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

                "plus_button": (AppiumBy.ACCESSIBILITY_ID, "counter plus button"),
                "minus_button": (AppiumBy.ACCESSIBILITY_ID, "counter minus button"),
                "product_counter": (AppiumBy.ACCESSIBILITY_ID, "counter amount"),
                "add_to_cart": (AppiumBy.ACCESSIBILITY_ID, "Add To Cart button"),
                "product_highlights": (
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    'new UiSelector().text("Product Highlights")'
                ),
            }

        elif self.platform == "ios":
            locators = {
                "textview": (AppiumBy.CLASS_NAME, "XCUIElementTypeStaticText"),
                "back": (AppiumBy.ACCESSIBILITY_ID, "navigation back button"),
                "product_detail_name": (
                    AppiumBy.IOS_CLASS_CHAIN,
                  '**/XCUIElementTypeOther[`name == "container header"`]/**/XCUIElementTypeStaticText',
                ),
                "product_detail_price": (AppiumBy.ACCESSIBILITY_ID, "product price"),
                "product_detail_des": (AppiumBy.ACCESSIBILITY_ID, "product description"),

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

                "back_button": (AppiumBy.ACCESSIBILITY_ID, "navigation back button"),
                "plus_button": (AppiumBy.ACCESSIBILITY_ID, "counter plus button"),
                "minus_button": (AppiumBy.ACCESSIBILITY_ID, "counter minus button"),
                "product_counter": (AppiumBy.ACCESSIBILITY_ID, "counter amount"),
                "add_to_cart": (AppiumBy.ACCESSIBILITY_ID, "Add To Cart button"),
                "product_highlights": (AppiumBy.ACCESSIBILITY_ID, "Product Highlights"),
            }
        return locators[name]

    # Actions
    def click_back(self):
        self.wait.until(
            EC.element_to_be_clickable(
                self._get_locator("back_button")
            )
        ).click()

    def wait_for_page(self, product_name):
        self.wait.until(
            EC.text_to_be_present_in_element(
                self._get_locator("product_detail_name"),
                product_name
            )
        )

    def find_product_highlights(self):
        highlight = self.find_target_element(
            direction="down",
            max_scrolls=3,
            parent_locator = self._get_locator("product_highlights")
        )
        return highlight.text

    def is_in_detail_page(self):
        highlight = self.find_target_element(
            direction="down",
            max_scrolls=3,
            parent_locator= self._get_locator("product_highlights"),
        )
        if highlight == None:
            return False
        else:
            return True
        
    def get_detail_info(self):
        name = self.find_target_element(
            direction="down",
            max_scrolls=5,
            parent_locator=self._get_locator("product_detail_name")
        )

        price = self.find_target_element(
            direction="down",
            max_scrolls=5,
            parent_locator=self._get_locator("product_detail_price")
        )

        des = self.find_target_element(
            direction="down",
            max_scrolls=5,
            parent_locator=self._get_locator("product_detail_des"),
        )

        return {
            "name": name.text.strip(),
            "price": price.text.strip(),
            "des": des.text.strip(),
        }

    def is_activate_add_to_cart(self):
        add_to_cart = self.wait.until(
            EC.visibility_of_element_located(
                self._get_locator("add_to_cart")
            )
        )
        activate_status = add_to_cart.get_attribute("enabled")

        if activate_status == "true":
            return True
        
        elif activate_status == "false":
            return False

    def get_color_circle_bounds(self, color):
        color_circle = self.find_element(
            self._get_locator(f"{color}_circle")
        )
        return color_circle.rect


    def capture_color_circle_status(self, color):
        color_circle = self.find_element(
            self._get_locator(f"{color}_circle")
        )

        image = Image.open(
            BytesIO(color_circle.screenshot_as_png)
        ).convert("RGB")

        return image.copy()


    def is_color_circle_changed(
        self,
        before,
        after,
        pixel_threshold=20,
        change_ratio=0.01
    ):
        if before.size != after.size:
            raise ValueError(
                f"each img size different"
                f"Before: {before.size}, After: {after.size}"
            )

        diff = ImageChops.difference(before, after)
        diff_gray = diff.convert("L")

        diff_mask = diff_gray.point(
            lambda pixel: 255 if pixel > pixel_threshold else 0
        )

        changed_pixels = diff_mask.histogram()[255]
        total_pixels = before.width * before.height

        return changed_pixels / total_pixels > change_ratio


    def save_color_circle_images(
    self,
    before,
    after
    ):
        project_root = Path(__file__).resolve().parent.parent
        result_dir = project_root / "test_artifacts"

        result_dir.mkdir(parents=True, exist_ok=True)

        existing_numbers = []

        for path in result_dir.glob("color_circle_*_before.png"):
            try:
                number = int(
                    path.stem.split("_")[2]
                )
                existing_numbers.append(number)
            except (ValueError, IndexError):
                continue

        next_number = max(existing_numbers, default=0) + 1
        file_prefix = f"color_circle_{next_number:03d}"

        images = {
            "before": before,
            "after": after,
        }

        for status, image in images.items():
            image_path = result_dir / f"{file_prefix}_{status}.png"
            image.save(image_path)

            print(f"[Image Debug] {status}: {image_path}")


    def verify_color_circle_status(
        self,
        colors,
        before,
        after
    ):
        if not colors:
            raise ValueError("empty colors list")

        is_changed = self.is_color_circle_changed(
            before,
            after
        )

        if len(colors) == 1:
            result = not is_changed
        else:
            result = is_changed

        if not result:
            self.save_color_circle_images(
                before=before,
                after=after
            )

        return result


    def click_color_circle(self, color):
        self.find_element(
            self._get_locator(f"{color}_circle")
        ).click()

        time.sleep(0.5)


    def click_plus_button(self):
        self.find_element(
            self._get_locator("plus_button")
        ).click()

    def click_minus_button(self):
        self.find_element(
            self._get_locator("minus_button")
        ).click()

    def get_product_counter(self):
        counterbox = self.find_element(
            self._get_locator("product_counter")
        )

        counter = counterbox.find_element(
            *self._get_locator("textview")
        )
        return (counter.text.strip())

    def get_cart_badge_count(self):
        return self.header.get_cart_count()
    
    def click_review_star(self, star_number):
        star = self.wait.until(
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
    
    def click_add_cart(self):
        self.find_element(
            self._get_locator("add_to_cart")
        ).click()

    def go_to_cart(self):
        self.header.click_cart_badge()
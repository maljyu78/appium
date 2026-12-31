import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.support import expected_conditions as EC

from appium.webdriver.common.appiumby import AppiumBy

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.platform = driver.platform.lower()
        self.wait = WebDriverWait(self.driver, 10)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        self.find_element(locator).click()

    def enter_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.enter_text(text)

    def get_text(self, locator):
        return self.find_element(locator).text

    def hide_keyboard(self):
        try:
            if not self.driver.is_keyboard_shown():
                return True
            
            time.sleep(0.3)

            if self.platform == "android":
                self.driver.hide_keyboard()

            elif self.platform == "ios":
                screen_size = self.driver.get_window_size()

                x = screen_size["width"] // 2
                y = int(screen_size["height"] * 0.25)

                self.driver.tap([(x, y)])

        except WebDriverException:
            raise RuntimeError("Failed to hide keyboard")

    def backspace(self):
        if self.platform == "android":
            self.driver.press_keycode(67)

        elif self.platform == "ios":
            self.driver.switch_to.active_element.send_keys("\b")

    def go_back(self):
        if self.platform == "android":
            self.driver.press_keycode(4)

        elif self.platform == "ios":
            self.click_back()

    def scroll_down(self) -> bool:
        screen_size = self.driver.get_window_size()
        width = screen_size["width"]
        height = screen_size["height"]
        
        left = int(width * 0.1)
        top = int(height * 0.2)
        area_width = int(width * 0.6)
        area_height = int(height * 0.4)

        if self.platform == "android":
            percent = 0.15
            self.driver.execute_script(
                "mobile: scrollGesture",
                {
                    "left": left,
                    "top": top,
                    "width": area_width,
                    "height": area_height,
                    "direction": "down",
                    "percent": percent,
                },
            )
            return True

        elif self.platform == "ios":
            percent = 0.5
            center_x = int(width * 0.5)

            drag_distance = int(area_height * percent)
            start_y = int(top + area_height * 0.85)
            end_y = max(top, int(start_y - drag_distance))

            try:
                self.driver.execute_script(
                    "mobile: dragFromToForDuration",
                    {
                        "duration": 0.4,
                        "fromX": center_x,
                        "fromY": start_y,
                        "toX": center_x,
                        "toY": end_y,
                    },
                )
                return True
            except WebDriverException:
                return False

        else:
            raise NotImplementedError(
                f"Scroll is not implemented for platform: {self.platform}"
            )

    def scroll_up(self) -> bool:
        screen_size = self.driver.get_window_size()
        width = screen_size["width"]
        height = screen_size["height"]
        
        left = int(width * 0.1)
        top = int(height * 0.2)
        area_width = int(width * 0.6)
        area_height = int(height * 0.4)

        if self.platform == "android":
            percent = 0.3
            self.driver.execute_script(
                "mobile: scrollGesture",
                {
                    "left": left,
                    "top": top,
                    "width": area_width,
                    "height": area_height,
                    "direction": "up",
                    "percent": percent,
                },
            )
            return True

        elif self.platform == "ios":
            percent = 0.5
            center_x = int(width * 0.5)

            drag_distance = int(area_height * percent)
            start_y = int(top + area_height * 0.15)
            end_y = min(top + area_height, start_y + drag_distance)

            try:
                self.driver.execute_script(
                    "mobile: dragFromToForDuration",
                    {
                        "duration": 0.4,
                        "fromX": center_x,
                        "fromY": start_y,
                        "toX": center_x,
                        "toY": end_y,
                    },
                )
                return True
            except WebDriverException:
                return False

        else:
            raise NotImplementedError(
                f"Scroll is not implemented for platform: {self.platform}"
            )

    def find_target_element(
        self,
        direction,
        max_scrolls,
        parent_locator,
        additional_condition=None
    ):
        if direction == "down":
            return self._find_element_with_down_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                additional_condition=additional_condition
            )
        elif direction == "up":
            return self._find_element_with_up_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                additional_condition=additional_condition
            )


    def find_target_element_one_child(
        self,
        direction,
        max_scrolls,
        parent_locator,
        child_locator,
        additional_condition=None
    ):
        if direction == "down":
            return self._find_element_with_down_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[child_locator],
                additional_condition=additional_condition
            )
        elif direction == "up":
            return self._find_element_with_up_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[child_locator],
                additional_condition=additional_condition
            )

    def find_target_element_two_child(
        self,
        direction,
        max_scrolls,
        parent_locator,
        child_locator1,
        child_locator2,
        additional_condition=None
    ):
        if direction == "down":
            return self._find_element_with_down_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[
                    child_locator1,
                    child_locator2
                ],
                additional_condition=additional_condition
            )
        elif direction == "up":
            return self._find_element_with_up_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[
                    child_locator1,
                    child_locator2
                ],
                additional_condition=additional_condition
            )

    def find_target_element_three_child(
        self,
        direction,
        max_scrolls,
        parent_locator,
        child_locator1,
        child_locator2,
        child_locator3,
        additional_condition=None
    ):
        if direction == "down":
            return self._find_element_with_down_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[
                    child_locator1,
                    child_locator2,
                    child_locator3
                ],
                additional_condition=additional_condition
            )
        elif direction == "up":
            return self._find_element_with_up_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[
                    child_locator1,
                    child_locator2,
                    child_locator3
                ],
                additional_condition=additional_condition
            )
    def find_target_element_four_child(
            self,
            direction,
            max_scrolls,
            parent_locator,
            child_locator1,
            child_locator2,
            child_locator3,
            child_locator4,
            additional_condition=None
    ):
        if direction == "down":
            return self._find_element_with_down_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[
                    child_locator1,
                    child_locator2,
                    child_locator3,
                    child_locator4
                ],
                additional_condition=additional_condition
            )
        elif direction == "up":
            return self._find_element_with_up_scrolling(
                max_scrolls,
                parent_locator=parent_locator,
                child_locators=[
                    child_locator1,
                    child_locator2,
                    child_locator3,
                    child_locator4
                ],
                additional_condition=additional_condition
            )
        
    def _find_element_with_down_scrolling(
        self,
        max_scrolls,
        parent_locator,
        child_locators=None,
        additional_condition=None
    ):
        time.sleep(0.5)
        
        for scroll_count in range(max_scrolls + 1):

            parent_elements = self.driver.find_elements(
                *parent_locator
            )

            for parent_element in parent_elements:

                if not parent_element.is_displayed():
                    continue

                if child_locators:
                    child_found = all(
                        parent_element.find_elements(*locator)
                        for locator in child_locators
                    )

                    if not child_found:
                        continue

                if additional_condition is not None:
                    if not additional_condition(parent_element):
                        continue

                return parent_element

            if scroll_count < max_scrolls:
                if not self.scroll_down():
                    break

        return None

    def _find_element_with_up_scrolling(
            self,
            max_scrolls,
            parent_locator,
            child_locators=None,
            additional_condition=None
        ):

            for scroll_count in range(max_scrolls + 1):

                parent_elements = self.driver.find_elements(
                    *parent_locator
                )

                for parent_element in parent_elements:

                    if not parent_element.is_displayed():
                        continue

                    if child_locators:
                        child_found = all(
                            parent_element.find_elements(*locator)
                            for locator in child_locators
                        )

                        if not child_found:
                            continue

                    if additional_condition is not None:
                        if not additional_condition(parent_element):
                            continue

                    return parent_element

                if scroll_count < max_scrolls:
                    if not self.scroll_up():
                        break

            return None

    def clean_all_text(self, box):
        while box:
            self.backspace()
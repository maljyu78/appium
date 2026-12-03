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
            if self.platform == "android" :
                self.driver.hide.keyboard()

            elif self.platform == "ios":
                self.click((AppiumBy.ACCESSOBILITY_ID, "Done"))

        except Exception as e:
            print('')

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
            area_width = int(width * 0.8)
            area_height = int(height * 0.6)
    
            if self.platform == "android":
                percent = 0.4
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
                percent = 0.7
                center_x = int(width * 0.5)

                drag_distance = int(area_height * percent)
                start_y = int(top + area_height)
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
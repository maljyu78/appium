import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import (
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.support import expected_conditions as EC

from pages.base import BasePage
from pages.components.header import SideMenuButton


class PermissionDialog(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

        self.side = SideMenuButton(driver)

        self.ios_alert_timeout = 10
        self.ios_retry_interval = 0.5

    # Locator
    def _get_locator(self, name):
        if self.platform == "android":
            locators = {
                "permission_message": (
                    AppiumBy.ID,
                    "com.android.permissioncontroller:id/permission_message"
                ),
                "google_message": (
                    AppiumBy.ID,
                    "com.google.android.gms:id/message"
                ),
                "alert_message": (
                    AppiumBy.ID,
                    "android:id/alertTitle"
                ),
                "allow_button": (
                    AppiumBy.ID,
                    "android:id/button1"
                ),
                "deny_button": (
                    AppiumBy.ID,
                    "android:id/button2"
                ),
                "while_using_app": (
                    AppiumBy.ID,
                    "com.android.permissioncontroller:id/permission_allow_foreground_only_button"
                ),
                "only_this_time": (
                    AppiumBy.ID,
                    "com.android.permissioncontroller:id/permission_allow_one_time_button"
                ),
                "permission_deny_button": (
                    AppiumBy.ID,
                    "com.android.permissioncontroller:id/permission_deny_button"
                ),
            }

        elif self.platform == "ios":
            locators = {
                "google_message": (
                    AppiumBy.IOS_PREDICATE,
                    'type == "XCUIElementTypeAlert" AND name CONTAINS "Google"'
                ),
                "alert_message": (
                    AppiumBy.CLASS_NAME,
                    "XCUIElementTypeAlert"
                ),
                "reset_dialog_title": (
                    AppiumBy.IOS_PREDICATE,
                    'name == "Reset App State" AND label == "Reset App State" AND value == "Reset App State"'
                ),
                "reset_done_title": (
                    AppiumBy.IOS_PREDICATE,
                    'name == "App State has been reset." AND label == "App State has been reset." AND type == "XCUIElementTypeAlert"'
                ),
                "logout_dialog_title": (
                    AppiumBy.IOS_PREDICATE,
                    'name == "Log Out" AND label == "Log Out" AND type == "XCUIElementTypeAlert"'
                ),
                "logout_done_title": (
                    AppiumBy.IOS_PREDICATE,
                    'name == "You are successfully logged out." AND label == "You are successfully logged out." AND type == "XCUIElementTypeAlert"'
                ),
                "biometric_dialog_title": (
                    AppiumBy.IOS_PREDICATE,
                    'name == "Biometrics" AND label == "Biometrics" AND type == "XCUIElementTypeAlert"'
                ),
                "reset_button": (
                    AppiumBy.ID,
                    "Reset App"
                ),
                "ok_button": (
                    AppiumBy.ID,
                    "OK"
                ),
                "log_out_button": (
                    AppiumBy.IOS_PREDICATE,
                    'name == "Log Out" AND label == "Log Out" AND type == "XCUIElementTypeButton"'
                ),
            }

        else:
            raise ValueError(
                f"Unsupported platform: {self.platform}"
            )

        return locators[name]

    # Action
    def _get_ios_alert_buttons(self):
        return self.driver.execute_script(
            "mobile: alert",
            {"action": "getButtons"}
        )

    def _wait_for_ios_alert(self, timeout=None):
        timeout = timeout or self.ios_alert_timeout

        start_time = time.monotonic()

        while time.monotonic() - start_time < timeout:
            try:
                buttons = self._get_ios_alert_buttons()

                if buttons:
                    return buttons

            except WebDriverException as e:
                print(
                    f"[ERROR] {type(e).__name__}: {e}"
                )

            time.sleep(self.ios_retry_interval)

        raise TimeoutException(
            f"iOS system alert not found within {timeout}s"
        )

    def is_message_displayed(self, locator_name, timeout=5):
        if (
            self.platform == "ios"
            and locator_name == "permission_message"
        ):
            try:
                self._wait_for_ios_alert(timeout)
                return True

            except TimeoutException as e:
                print(
                    f"[ERROR] {type(e).__name__}: {e}"
                )
                return False

        locator = self._get_locator(locator_name)

        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True

        except TimeoutException as e:
            print(
                f"[ERROR] {type(e).__name__}: {e}"
            )
            return False

    def allow_permission(self):
        if self.platform == "android":
            self.allow_only_this_time()

        elif self.platform == "ios":
            self.allow_ios_permission()

        else:
            raise ValueError(
                f"Unsupported platform: {self.platform}"
            )

    def allow_ios_permission(self):
        try:
            buttons = self._wait_for_ios_alert()

            allow_button_labels = (
                "확인",
                "앱을 사용하는 동안 허용",
                "한 번 허용",
            )

            button_label = next(
                (
                    label
                    for label in allow_button_labels
                    if label in buttons
                ),
                None
            )

            if button_label is None:
                raise RuntimeError(
                    f"No supported allow button found. "
                    f"Available buttons: {buttons}"
                )

            self.driver.execute_script(
                "mobile: alert",
                {
                    "action": "accept",
                    "buttonLabel": button_label
                }
            )

        except Exception as e:
            print(
                f"[ERROR] {type(e).__name__}: {e}"
            )
            raise

    def get_permission_message_status(self):
        if self.platform == "android":
            return self.is_message_displayed(
                "permission_message"
            )

        elif self.platform == "ios":
            try:
                self._wait_for_ios_alert()
                return True

            except TimeoutException as e:
                print(
                    f"[ERROR] {type(e).__name__}: {e}"
                )
                return False

    def get_google_message_status(self):
        return self.is_message_displayed(
            "google_message"
        )

    def click_agree_button(self):
        if self.platform == "android":
            locator = self._get_locator("allow_button")

        elif self.platform == "ios":
            if self.is_message_displayed("reset_dialog_title"):
                locator = self._get_locator("reset_button")

            elif self.is_message_displayed("reset_done_title"):
                locator = self._get_locator("ok_button")

            elif self.is_message_displayed("logout_dialog_title"):
                locator = self._get_locator("log_out_button")

            elif self.is_message_displayed("biometric_dialog_title"):
                locator = self._get_locator("ok_button")

            elif self.is_message_displayed("logout_done_title"):
                locator = self._get_locator("ok_button")

            else:
                raise RuntimeError(
                    "No supported iOS agree dialog was found."
                )

        else:
            raise ValueError(
                f"Unsupported platform: {self.platform}"
            )

        try:
            element = self.wait.until(
                EC.element_to_be_clickable(locator)
            )

            element.click()

        except Exception as e:
            print(
                f"[ERROR] {type(e).__name__}: {e}"
            )
            raise

    def get_alert_message_status(self):
        return self.is_message_displayed(
            "alert_message"
        )

    def allow_only_this_time(self):
        locator = self._get_locator("only_this_time")

        try:
            element = self.wait.until(
                EC.element_to_be_clickable(locator)
            )

            element.click()

        except Exception as e:
            print(
                f"[ERROR] {type(e).__name__}: {e}"
            )
            raise

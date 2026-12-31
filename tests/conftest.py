import pytest
import subprocess
import re
import sys
import time
import socket

from enum import Enum
from pathlib import Path
from importlib.metadata import version, PackageNotFoundError

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions
from appium.webdriver.appium_service import AppiumService
from appium.webdriver.common.appiumby import AppiumBy

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from pages.product import ProductPage
from pages.app import AppPage
from pages.login import LoginPage
from pages.product_detail import ProductDetailPage
from pages.cart import CartPage
from pages.checkout import CheckOutPage

# ==================================================
# 1. Platform
# ==================================================

class OStype(Enum):
    ANDROID = "android"
    IOS = "ios"


# ==================================================
# 2. Common configuration
# ==================================================

APPIUM_HOST = "127.0.0.1"
APPIUM_PORT = 4723
APPIUM_URL = f"http://{APPIUM_HOST}:{APPIUM_PORT}"

MAX_RETRIES = 3
RETRY_DELAY = 2

BASE_DIR = Path(__file__).resolve().parent.parent
APP_DIR = BASE_DIR / "apps"

APP_PATHS = {
    OStype.ANDROID: APP_DIR / "Android-MyDemoAppRN.1.3.0.build-244.apk",
    OStype.IOS: APP_DIR / "iOS-Simulator-MyRNDemoApp.1.3.0-162.zip",
}


# ==================================================
# 3. Command execution
# ==================================================

def run_command(command):

    return subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=True,
        timeout=15
    )


# ==================================================
# 4. Android device detection
# ==================================================

def detect_android_devices():

    devices = []

    result = run_command(["adb", "devices"])

    for line in result.stdout.splitlines():

        parts = line.split()

        if len(parts) != 2 or parts[1] != "device":
            continue

        udid = parts[0]

        model = run_command([
            "adb", "-s", udid,
            "shell", "getprop", "ro.product.model"
        ]).stdout.strip()

        os_version = run_command([
            "adb", "-s", udid,
            "shell", "getprop", "ro.build.version.release"
        ]).stdout.strip()

        devices.append({
            "platform": OStype.ANDROID,
            "udid": udid,
            "device_name": model,
            "os_version": os_version
        })

    return devices


# ==================================================
# 5. iOS Simulator detection
# ==================================================

def detect_ios_devices():

    devices = []

    result = run_command([
        "xcrun", "simctl",
        "list", "devices", "booted"
    ])

    for line in result.stdout.splitlines():

        match = re.match(
            r"^\s*(.*?)\s+\(([0-9A-Fa-f-]{36})\)\s+\(Booted\)",
            line
        )

        if not match:
            continue

        device_name = match.group(1)
        udid = match.group(2)

        os_version = run_command([
            "xcrun", "simctl", "getenv",
            udid, "SIMULATOR_RUNTIME_VERSION"
        ]).stdout.strip()

        devices.append({
            "platform": OStype.IOS,
            "udid": udid,
            "device_name": device_name,
            "os_version": os_version
        })

    return devices


# ==================================================
# 6. Device detection with retry
# ==================================================

def detect_current_device():

    for attempt in range(1, MAX_RETRIES + 1):

        print(
            f"\n[INFO] Detecting active device "
            f"({attempt}/{MAX_RETRIES})"
        )

        detected_devices = []

        try:
            detected_devices.extend(detect_android_devices())

        except (
            FileNotFoundError,
            subprocess.CalledProcessError,
            subprocess.TimeoutExpired
        ) as e:
            print(f"[WARNING] Android detection failed: {e}")

        try:
            detected_devices.extend(detect_ios_devices())

        except (
            FileNotFoundError,
            subprocess.CalledProcessError,
            subprocess.TimeoutExpired
        ) as e:
            print(f"[WARNING] iOS detection failed: {e}")

        if len(detected_devices) > 1:
            raise RuntimeError(
                "Multiple devices detected. "
                "Please leave only one device running."
            )

        if len(detected_devices) == 1:

            device_info = detected_devices[0]

            print("\n========== DEVICE INFORMATION ==========")
            print(f"Platform    : {device_info['platform'].value}")
            print(f"Device Name : {device_info['device_name']}")
            print(f"OS Version  : {device_info['os_version']}")
            print("=========================================\n")

            return device_info

        if attempt < MAX_RETRIES:
            time.sleep(RETRY_DELAY)

    raise RuntimeError(
        "No active device detected. "
        "Please check your Android Emulator or iOS Simulator."
    )


# ==================================================
# 7. Environment information
# ==================================================

def get_package_version(package_name):

    try:
        return version(package_name)

    except PackageNotFoundError:
        return "Unknown"


def get_environment_info(device_info):

    return {
        "Platform": device_info["platform"].value,
        "Device Name": device_info["device_name"],
        "OS Version": device_info["os_version"],
        "Appium Python Client": get_package_version("Appium-Python-Client"),
        "Python Version": sys.version.split()[0]
    }


# ==================================================
# 8. Device information fixture
# ==================================================

@pytest.fixture(scope="session")
def device_info():

    return detect_current_device()


# ==================================================
# 9. Environment report fixture
# ==================================================

@pytest.fixture(scope="function", autouse=True)
def record_environment(
    request,
    device_info,
    record_property
):

    environment = get_environment_info(device_info)

    for key, value in environment.items():
        record_property(key, value)


# ==================================================
# 10. Appium Server readiness check
# ==================================================

def wait_for_server(host, port, timeout=30):

    start_time = time.monotonic()

    while time.monotonic() - start_time < timeout:

        try:
            with socket.create_connection(
                (host, port),
                timeout=1
            ):
                return True

        except OSError:
            time.sleep(1)

    return False


# ==================================================
# 11. Appium Server fixture
# ==================================================

@pytest.fixture(scope="session")
def appium_service():

    service = AppiumService()

    service.start(
        args=[
            "--address", APPIUM_HOST,
            "--port", str(APPIUM_PORT)
        ]
    )

    try:

        if not wait_for_server(APPIUM_HOST, APPIUM_PORT):
            raise RuntimeError(
                "Appium Server did not become ready."
            )

        print("\n[INFO] Appium Server Started.")

        yield service

    finally:

        if service.is_running:
            service.stop()

        print("\n[INFO] Appium Server Stopped.")


# ==================================================
# 12. Appium Driver fixture
# ==================================================

@pytest.fixture(scope="function")
def driver(device_info, appium_service):

    target_platform = device_info["platform"]
    app_path = APP_PATHS[target_platform]

    if not app_path.exists():
        raise FileNotFoundError(
            f"Application file not found: {app_path}"
        )

    # ----------------------------------------------
    # Android Capability
    # ----------------------------------------------

    if target_platform == OStype.ANDROID:

        options = UiAutomator2Options()

        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"

    # ----------------------------------------------
    # iOS Capability
    # ----------------------------------------------

    elif target_platform == OStype.IOS:

        options = XCUITestOptions()

        options.platform_name = "iOS"
        options.automation_name = "XCUITest"

    else:
        raise RuntimeError(
            f"Unsupported platform: {target_platform}"
        )

    # ----------------------------------------------
    # Common Capability
    # ----------------------------------------------

    options.udid = device_info["udid"]
    options.device_name = device_info["device_name"]
    options.platform_version = device_info["os_version"]
    options.app = str(app_path)

    print(
        f"\n[INFO] Creating Driver: "
        f"{device_info['device_name']}"
    )

    driver = webdriver.Remote(
        APPIUM_URL,
        options=options
    )

    driver.platform = target_platform.value

    try:

        # ------------------------------------------
        # Android permission dialog
        # ------------------------------------------

        if target_platform == OStype.ANDROID:

            try:
                dont_show_btn = WebDriverWait(
                    driver, 4
                ).until(
                    EC.element_to_be_clickable(
                        (AppiumBy.ID, "android:id/button1")
                    )
                )

                dont_show_btn.click()

            except TimeoutException:
                print(
                    "[INFO] Android permission dialog "
                    "not displayed."
                )

        # ------------------------------------------
        # iOS Typing Speed
        # ------------------------------------------
        if target_platform == OStype.IOS:
            driver.update_settings({
                "maxTypingFrequency": 20
            })

        yield driver

    finally:

        driver.quit()

        print("[INFO] Appium Driver Closed.")


# ==================================================
# 13. Page Object fixtures
# ==================================================

@pytest.fixture
def product_page(driver):
    return ProductPage(driver)


@pytest.fixture
def app_page(driver):
    return AppPage(driver)


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def detail_page(driver):
    return ProductDetailPage(driver)

@pytest.fixture
def cart_page(driver):
    return CartPage(driver)

@pytest.fixture
def checkout_page(driver):
    return CheckOutPage(driver)
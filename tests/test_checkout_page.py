import random
import pytest

from data.testdata import (
    ProductData,
    SideMenu,
    ContainerHeader,
    AccountData,
    CheckOutDescription,
    ShippingAdress,
    PaymentInfo,
    ErrorMessages,
    CheckOutDescription,
)

@pytest.fixture(autouse= True)
def precondition(request, checkout_page):
    if request.node.get_closest_marker("skip_precondition"):
        return

    random_count = random.randint(0, 5)
    product = ProductData.products_data[random_count]
    name = product["name"]

    menu_name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.vaild_user["username"]
    pw = AccountData.vaild_user["password"]

    checkout_page.enter_checkout_page(name, menu_name, id, pw)

@pytest.mark.skip_precondition
def test_id_001_enter_checkout_before_login(checkout_page):
    random_count = random.randint(0, 5)
    product = ProductData.products_data[random_count]
    name = product["name"]
    expected_title = ContainerHeader.names[8]

    checkout_page.enter_checkout_page_before_login(name)

    actual_title = checkout_page.get_title_name()

    assert expected_title == actual_title, \
    "[F] Failed enter login page"

def test_id_002_enter_checkout_after_login(checkout_page):
    expected_title = ContainerHeader.names[13]
    actaul_title = checkout_page.get_title_name()

    assert expected_title == actaul_title, \
    "[F] Failed enter check out page"

def test_id_003_displayed_checkout_info(checkout_page):
    for shipping in ShippingAdress.info:
        target = shipping["text"]

        assert checkout_page.is_displayed_info(shipping["id"], target) is True, \
        "[F] Check out information undisplayed"

def test_id_004_fill_shipping_address_information(checkout_page):
    for shipping in ShippingAdress.info:
        expected_result = shipping["info"]
        checkout_page.fill_information(shipping["id"], shipping["info"])

        actual_result = checkout_page.get_text_fill_box(shipping["id"])

        assert expected_result == actual_result, \
        "[F] information does not matched"

def test_id_005_click_to_payment_empty_only_fullname(checkout_page):
    for index, shipping in enumerate(ShippingAdress.info):
        if index == 0:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    error_msg = ErrorMessages.shipping_info_empty_error[0]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Error message does not matched"

def test_id_006_click_to_payment_empty_only_address_line1(checkout_page):
    for index, shipping in enumerate(ShippingAdress.info):
        if index == 1:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    error_msg = ErrorMessages.shipping_info_empty_error[1]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Error message does not matched"

def test_id_007_click_to_payment_empty_only_address_line2(checkout_page):
    for index, shipping in enumerate(ShippingAdress.info):
        if index == 2:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    target = CheckOutDescription.text[1]
    actual_result = checkout_page.description_is_displayed(target)
    
    assert actual_result is True, \
    "[F] Error message does not matched"

def test_id_008_click_to_payment_empty_only_city(checkout_page):
    for index, shipping in enumerate(ShippingAdress.info):
        if index == 3:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    error_msg = ErrorMessages.shipping_info_empty_error[2]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Error message does not matched"

def test_id_009_click_to_payment_empty_only_zip_code(checkout_page):
    for index, shipping in enumerate(ShippingAdress.info):
        if index == 5:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    error_msg = ErrorMessages.shipping_info_empty_error[3]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Error message does not matched"

def test_id_010_click_to_payment_empty_only_country(checkout_page):
    for index, shipping in enumerate(ShippingAdress.info):
        if index == 6:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    error_msg = ErrorMessages.shipping_info_empty_error[4]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Error message does not matched"

def test_id_011_click_to_payment_empty_only_state_region(checkout_page):
    for index, shipping in enumerate(ShippingAdress.info):
        if index == 4:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    target = CheckOutDescription.text[1]
    actual_result = checkout_page.description_is_displayed(target)
    
    assert actual_result is True, \
    "[F] Error message does not matched"

def test_id_012_click_to_payment_empty_all_info(checkout_page):
    checkout_page.click_payment_button()

    for shipping in ShippingAdress.info:
        target = shipping["id"]

        for error_msg in ErrorMessages.shipping_info_empty_error:
            if error_msg["name"] != f"{target}_error":
                continue

            expected_result = error_msg["des"]
            actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

            assert expected_result == actual_result, \
            "[F] Error message does not matched"

def test_id_013_click_to_payment_filled_selection_info(checkout_page): 
    for shipping in ShippingAdress.info:
        if "*" in shipping["text"]:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for error_msg in ErrorMessages.shipping_info_empty_error:
        expected_result = error_msg["des"]
        actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

        assert expected_result == actual_result, \
        "[F] Error message does not matched"

def test_id_014_click_to_payment_filled_just_must_info(checkout_page):
    description = CheckOutDescription.text

    for shipping in ShippingAdress.info:
        if not "*" in shipping["text"]:
            continue
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    target1 = description[1]
    assert checkout_page.description_is_displayed(target1) is True, \
    "[F] Payment description does not matched"

    target2 = description[2]
    assert checkout_page.description_is_displayed(target2) is True, \
    "[F] Payment description does not matched"

def test_id_015_click_to_payment_filled_all_info(checkout_page):
    description = CheckOutDescription.text

    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    target1 = description[1]
    assert checkout_page.description_is_displayed(target1) is True, \
    "[F] Payment description does not matched"

    target2 = description[2]
    assert checkout_page.description_is_displayed(target2) is True, \
    "[F] Payment description does not matched"

def test_id_016_fill_payment_information(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for payment in PaymentInfo.info:
        checkout_page.fill_information(payment["id"], payment["info"])

        expected_result = payment["info"]
        actual_result = checkout_page.get_text_fill_box(payment["id"])

        assert actual_result == expected_result, \
        "[F] payment information does not matched"

def test_id_017_click_order_empty_only_full_name(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for index, payment in enumerate(PaymentInfo.info):
        if index == 0:
            continue

        checkout_page.fill_information(payment["id"], payment["info"])

    checkout_page.click_review_order_button()

    assert checkout_page.error_message_is_displayed(payment["id"]) is True, \
    "[F] Full name error message undisplayed"

    error_msg = ErrorMessages.payment_info_empty_error[0]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(payment["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Full name error message does not matched"

def test_id_018_click_order_empty_only_card_number(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for index, payment in enumerate(PaymentInfo.info):
        if index == 1:
            continue

        checkout_page.fill_information(payment["id"], payment["info"])

    checkout_page.click_review_order_button()

    assert checkout_page.error_message_is_displayed(payment["id"]) is True, \
    "[F] Full name error message undisplayed"

    error_msg = ErrorMessages.payment_info_empty_error[1]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(payment["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Full name error message does not matched"

def test_id_019_click_order_empty_only_expiration_date(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for index, payment in enumerate(PaymentInfo.info):
        if index == 2:
            continue

        checkout_page.fill_information(payment["id"], payment["info"])

    checkout_page.click_review_order_button()

    assert checkout_page.error_message_is_displayed(payment["id"]) is True, \
    "[F] Full name error message undisplayed"

    error_msg = ErrorMessages.payment_info_empty_error[2]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(payment["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Full name error message does not matched"

def test_id_020_click_order_empty_only_security_code(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for index, payment in enumerate(PaymentInfo.info):
        if index == 3:
            continue

        checkout_page.fill_information(payment["id"], payment["info"])

    checkout_page.click_review_order_button()

    assert checkout_page.error_message_is_displayed(payment["id"]) is True, \
    "[F] Full name error message undisplayed"

    error_msg = ErrorMessages.payment_info_empty_error[3]
    expected_result = error_msg["des"]
    actual_result = checkout_page.get_error_msg(payment["id"], error_msg["name"])

    assert expected_result == actual_result, \
    "[F] Full name error message does not matched"

def test_id_021_uncheck_billing_address_checkbox(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    checkout_page.click_billing_address_checkbox()

    for shipping in ShippingAdress.info:
        target = shipping["text"]
        actual_result = checkout_page.is_displayed_info(shipping["id"], target)

        assert actual_result is True, \
        "[F] shipping information field displayed"

def test_id_022_checked_billing_address_check_box(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for shipping in ShippingAdress.info:
        if shipping["id"] == "full_name":
            count = checkout_page.duplicate_element_count(shipping["id"], shipping["text"])
            assert count == 1, \
            "[F] shipping information field displayed"

        else:
            actual_result = checkout_page.is_displayed_info(shipping["id"], shipping["text"])

            assert actual_result is None, \
            "[F] shipping information field displayed"

def test_id_023_click_order_empty_all_info_unchecked_billing_address_check_box(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()
    checkout_page.click_review_order_button()

    for payment in PaymentInfo.info:
        target = payment["id"]

        assert checkout_page.error_message_is_displayed(target) is True, \
        f"[F] {target} error message undisplayed"

    for error_msg in ErrorMessages.payment_info_empty_error:
        expected_result = error_msg["des"]
        actual_result = checkout_page.get_error_msg(payment["id"], error_msg["name"])

        assert expected_result == actual_result, \
        f"[F] {target} error message does not matched"

    checkout_page.click_billing_address_checkbox()
    checkout_page.click_review_order_button()

    for shipping in ShippingAdress.info:
        target = shipping["id"]

        assert checkout_page.error_message_is_displayed(target) is True, \
        f"[F] {target} error message undisplayed"

    for error_msg in ErrorMessages.shipping_info_empty_error:
        if error_msg["name"] != f"{target}_error":
            continue

        expected_result = error_msg["des"]
        actual_result = checkout_page.get_error_msg(shipping["id"], error_msg["name"])

        assert expected_result == actual_result, \
        f"[F] {target} error message does not matched"

def test_id_024_click_order_filled_all_info_checked_billing_address_check_box(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for payment in PaymentInfo.info:
        checkout_page.fill_information(payment["id"], payment["info"])

    checkout_page.click_review_order_button()

    target = CheckOutDescription.text[3]
    actual_result = checkout_page.description_is_displayed(target)
    
    assert actual_result is True, \
    "[F] Error message does not matched"

def test_id_025_click_order_filled_all_info_unchecked_billing_addresss_check_box(checkout_page):
    full_name_count = 1
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for payment in PaymentInfo.info:
        checkout_page.fill_information(payment["id"], payment["info"])

        if payment["id"] == "full_name":
            full_name_count += 1

    checkout_page.click_billing_address_checkbox()

    for shipping in ShippingAdress.info:
        if shipping["id"] == "full_name" and full_name_count == 2:
            checkout_page.duplicate_fill_information(shipping["id"], shipping["info"])
        else:
            checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_review_order_button()

    target = CheckOutDescription.text[3]
    actual_result = checkout_page.description_is_displayed(target)
    
    assert actual_result is True, \
    "[F] Error message does not matched"

@pytest.mark.skip_precondition
def test_id_026_review_order_check_product_information(
        product_page,
        login_page,
        detail_page,
        app_page,
        cart_page,
        checkout_page
    ):
    menu_name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.vaild_user["username"]
    pw = AccountData.vaild_user["password"]

    login_page.enter_login_page(menu_name)
    login_page.login(id, pw)

    random_count = random.randint(0, 5)
    product = ProductData.products_data[random_count]
    name = product["name"]
    price = product["price"]
    colors = product["colors"]
    random_color_count = random.randint(0, (len(colors) - 1))
    color = colors[random_color_count]

    shipping_data = ShippingAdress.info
    payment_data = PaymentInfo.info

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_color_circle(color)
    detail_page.click_add_cart()

    app_page.click_cart_badge()

    cart_page.click_check_out_button()

    for shipping in shipping_data:
        checkout_page.fill_information(shipping["id"], shipping["info"])
    checkout_page.click_payment_button()

    for payment in payment_data:
        checkout_page.fill_information(payment["id"], payment["info"])
    checkout_page.click_review_order_button()

    actual_name, actual_price, actual_color = checkout_page.get_review_checkout_product_info(color)

    assert actual_name == name, \
    "[F] Product name does not matched"

    assert actual_price == price, \
    "[F] Product price does not matched"

    assert actual_color == color, \
    "[F] Product color does not matched"

    actual_shipping_list = checkout_page.get_delivery_information()

    for shipping_info in shipping_data:
        for actual_info in actual_shipping_list:
            if actual_info != shipping_info["info"]:
                assert f"[F] Shipping information does not matched {actual_info}, {shipping_info['info']}"
                continue

    actual_payment_list = checkout_page.get_payment_method_information()
    for payment_info in payment_data:
        for actual_info in actual_payment_list:
            if actual_info != payment_info["info"]:
                assert f"[F] Payment inforamtion does not matched {actual_info}, {payment_info['info']}"
                continue

@pytest.mark.skip_precondition
def test_id_027_check_review_order_total_price(
        product_page,
        login_page,
        detail_page,
        app_page,
        cart_page,
        checkout_page
    ):
    menu_name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.vaild_user["username"]
    pw = AccountData.vaild_user["password"]

    login_page.enter_login_page(menu_name)
    login_page.login(id, pw)

    random_count = random.randint(1, 6)
    product_total_price = 0
    dhl_standard = 5.99
    product_counts = []
    click_plus_counts = []

    shipping_data = ShippingAdress.info
    payment_data = PaymentInfo.info

    for _ in range(random_count):
        product_random_count = random.choice(
            [x for x in range(6) if x not in product_counts]
        )
        click_plus_random_count = random.choice(
            [x for x in range(6) if x not in click_plus_counts]
        )
        product_counts.append(product_random_count)
        click_plus_counts.append(click_plus_random_count)

        product = ProductData.products_data[product_random_count]
        name = product["name"]
        price = float(product["price"])
        product_total_price += price
        colors = product["colors"]
        random_color_count = random.randint(0, (len(colors) - 1))
        color = colors[random_color_count]

        card = product_page.find_product_card(name)
        product_page.click_product(card)

        detail_page.click_color_circle(color)
        for _ in range(0, click_plus_random_count -1):
            detail_page.click_plus_button()
            product_total_price += price
        detail_page.click_add_cart()
        detail_page.go_back()

    product_total_price += dhl_standard
    product_total_price = str(round(product_total_price, 2))

    app_page.click_cart_badge()

    cart_page.click_check_out_button()

    for shipping in shipping_data:
        checkout_page.fill_information(shipping["id"], shipping["info"])
    checkout_page.click_payment_button()

    for payment in payment_data:
        checkout_page.fill_information(payment["id"], payment["info"])
    checkout_page.click_review_order_button()

    actual_total_price = checkout_page.get_total_price()

    assert actual_total_price == product_total_price, \
    "[F] Total price does not matched"


def test_id_028_check_checkout_complete(checkout_page):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for payment in PaymentInfo.info:
        checkout_page.fill_information(payment["id"], payment["info"])

    checkout_page.click_review_order_button()

    checkout_page.click_place_order_button()

    actual_texts = checkout_page.get_complete_checkout_text()

    for index, expected_des in enumerate(CheckOutDescription.text):
        skip_index = [0, 1, 2, 3]

        if index == skip_index:
            continue

        for actual_text in actual_texts:
            if actual_text != expected_des:
                assert "[F] Checkout complete text was wrong"
                continue

def test_id_029_click_continue_shopping_button(
        product_page,
        app_page,
        checkout_page
    ):
    for shipping in ShippingAdress.info:
        checkout_page.fill_information(shipping["id"], shipping["info"])

    checkout_page.click_payment_button()

    for payment in PaymentInfo.info:
        checkout_page.fill_information(payment["id"], payment["info"])

    checkout_page.click_review_order_button()
    checkout_page.click_place_order_button()
    checkout_page.click_continue_shopping_button()

    expected_title = ContainerHeader.names[0]
    actual_title = product_page.get_title_name()

    assert actual_title == expected_title, \
    "[F] Failed enter product page"

    cart_badge_count = app_page.check_cart_count()

    assert cart_badge_count is False, \
    "[F] Failed reset cart badge count"

def test_id_030_click_side_menu(app_page):
    app_page.open_side_menu()

    for button_names in SideMenu.button_names:
        assert app_page.check_side_menu(button_names) is True, \
        f"{button_names} Side menu undisplayed"

def test_id_031_click_catalog_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    catalog_button = SideMenu.button_data["Catalog"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(catalog_button)

    actual_title_name = app_page.get_title_name()

    assert product_page.catalog_displayed() is True, \
        "[F] product page undisplayed"

    assert expected_title_name[0] == actual_title_name, \
        "[F] product page title is wrong"

def test_id_032_click_webview_button(app_page):
    expected_title_name = ContainerHeader.names
    webview_button = SideMenu.button_data["Webview"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(webview_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[1] == actual_title_name, \
        "[F] Webview page undisplayed"

def test_id_033_click_qr_scan_button(app_page):
    expected_title_name = ContainerHeader.names
    qr_scan_button = SideMenu.button_data["QR Scan"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(qr_scan_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[2] == actual_title_name, \
        "[F] QR Scan page undisplayed"

def test_id_034_click_geo_location_button(app_page):
    expected_title_name = ContainerHeader.names
    Geo_location_button = SideMenu.button_data["Geo Location"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(Geo_location_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[3] == actual_title_name, \
        "[F] Geo Location page undisplayed"

def test_id_035_click_drawing_button(app_page):
    expected_title_name = ContainerHeader.names
    drawing_button = SideMenu.button_data["Drawing"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(drawing_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[4] == actual_title_name, \
        "[F] Drawing page undisplayed"

def test_id_036_click_about_button(app_page):
    expected_title_name = ContainerHeader.names
    about_button = SideMenu.button_data["About"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(about_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[5] == actual_title_name, \
        "[F] About page undisplayed"

def test_id_037_click_reset_button(
        product_page,
        app_page,
        detail_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]
    catalog_button = SideMenu.button_data["Catalog"]["locator_name"]
    reset_button = SideMenu.button_data["Reset"]["locator_name"]
    
    app_page.open_side_menu()
    app_page.click_menu(catalog_button)

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()

    app_page.open_side_menu()
    app_page.click_menu(reset_button)

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    app_page.close_menu()

    app_page.find_cart_badge()
    cart_badge_count = app_page.check_cart_count()

    assert cart_badge_count is False, \
        "[F] Failed Reset App State"

def test_id_038_click_biometric_button(app_page):
    expected_title_name = ContainerHeader.names
    biometric_button = SideMenu.button_data["Biometric"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(biometric_button)

    if app_page.alert_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[6] == actual_title_name or \
    expected_title_name[7] == actual_title_name, \
        "[F] Biometric page undisplayed"

def test_id_039_click_login_button(app_page, login_page):
    expected_title_name = ContainerHeader.names
    login_button = SideMenu.button_data["Login"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(login_button)

    actual_title_name = login_page.get_title_name()

    assert expected_title_name[13] == actual_title_name, \
        "[F] login page undisplayed"

def test_id_040_click_logout_button(app_page, login_page):
    expected_title_name = ContainerHeader.names
    logout_button = SideMenu.button_data["Logout"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(logout_button)

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    actual_title_name = login_page.get_title_name()

    assert expected_title_name[8] == actual_title_name, \
        "[F] Failed LogOut"

def test_id_041_click_api_calls_button(app_page):
    expected_title_name = ContainerHeader.names
    api_calls_button = SideMenu.button_data["API Calls"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(api_calls_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[9] == actual_title_name, \
        "[F] API calls page undisplayed"

def test_id_042_click_bot_video_button(app_page):
    expected_title_name = ContainerHeader.names
    bot_video_button = SideMenu.button_data["Bot Video"]["locator_name"]

    app_page.open_side_menu()
    app_page.click_menu(bot_video_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[10] == actual_title_name, \
        "[F] Bot video page undisplayed"

def test_id_043_click_cart_badge(app_page, cart_page):
    expected_title_name = ContainerHeader.names

    app_page.click_cart_badge()
    actual_title_name = cart_page.get_title_name()

    assert actual_title_name == expected_title_name[12], \
    "[F] Cart page undisplayed"


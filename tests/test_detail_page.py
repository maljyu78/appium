from data.testdata import (
    ProductData,
    SideMenu,
    ContainerHeader,
    AccountData,
)

import random

def test_id_001_check_products_information(product_page, detail_page):
    for product in ProductData.products_data:
        name = product["name"]
        price = product["price"]
        des = product["des"]
        
        card = product_page.find_product_card(name)
        product_page.click_product(card)

        actual_product = detail_page.get_detail_info()
        actual_name = actual_product["name"]
        actual_price = actual_product["price"]
        actual_des = actual_product["des"]

        assert actual_name == name, (
            f"[F] Product name incorrect: "
            f"Expected={name}, "
            f"Actual={actual_name}"
        )

        assert price in actual_price, (
            f"[F] Product price incorrect: "
            f"Expected={price}, "
            f"Actual={actual_price}"
        )

        assert actual_des == des, (
            f"[F] Product info incorrect: "
            f"Expected={des}, "
            f"Actual={actual_des}"
        )
        detail_page.go_back()

def test_id_002_click_plus_and_minus_button(product_page, detail_page):
    for product in ProductData.products_data:
        name = product["name"]
        
        card = product_page.find_product_card(name)
        product_page.click_product(card)

        for i in range(1, 20):
            detail_page.click_plus_button()
            counter = detail_page.get_product_counter()

            assert counter == str(i + 1), (
                f"[F] Product counter incorrect after clicking plus button: "
                f"Expected={i + 1}, "
                f"Actual={counter}"
            )

        for i in range(20, 1, -1):
            detail_page.click_minus_button()
            counter = detail_page.get_product_counter()

            assert counter == str(i - 1), (
                f"[F] Product counter incorrect after clicking minus button: "
                f"Expected={i - 1}, "
                f"Actual={counter}"
            )
            
        detail_page.go_back()

def test_id_003_click_color_circle_button(product_page, detail_page):
    for product in ProductData.products_data:
        name = product["name"]
        colors = product["colors"]
        
        card = product_page.find_product_card(name)
        product_page.click_product(card)

        detail_page.wait_for_page(name)

        for color in colors:
            before = detail_page.capture_color_circle_status(color)
            detail_page.click_color_circle(color)
            after = detail_page.capture_color_circle_status(color)

            assert detail_page.verify_color_circle_status(colors, before, after), \
                "[F] Color circle status incorrect after clicking color circle button"
            
        detail_page.go_back()

def test_id_004_check_add_to_cart_button_status(product_page, detail_page):
    for product in ProductData.products_data:
        name = product["name"]

        card = product_page.find_product_card(name)
        product_page.click_product(card)

        detail_page.wait_for_page(name)

        for _ in range(1, 10):
            detail_page.click_plus_button()

            actual_result = detail_page.is_activate_add_to_cart()
            assert actual_result is True, \
            "[F] add to cart button is deactivate"

        for _ in range(10, 0, -1):
            detail_page.click_minus_button()

        actual_result = detail_page.is_activate_add_to_cart()
        assert actual_result is False, \
        "[F] add to cart button is activate"

        detail_page.go_back()

def test_id_005_click_review_stars(product_page, detail_page):
    for product in ProductData.products_data:
        name = product["name"]
        
        card = product_page.find_product_card(name)
        product_page.click_product(card)

        detail_page.wait_for_page(name)

        for i in range(1, 6):
            detail_page.click_review_star(i)

            assert detail_page.check_modal_button() is True, \
                "[F] Review message box undisplayed"

            detail_page.click_close_modal()

        detail_page.go_back()

def test_id_006_click_add_to_cart(
        product_page,
        detail_page,
        cart_page
    ):
    for product in ProductData.products_data:
        name = product["name"]
        colors = product["colors"]
        
        card = product_page.find_product_card(name)
        product_page.click_product(card)

        selected_color = random.choice(colors)
        selected_quantity = random.randint(1, 10)

        detail_page.click_color_circle(selected_color)

        for _ in range(selected_quantity - 1):
            detail_page.click_plus_button()

        detail_page.click_add_cart()

        detail_page.go_to_cart()

        actual_name, actual_color, actual_quantity = cart_page.get_product_info(name, selected_color)
        assert name == actual_name, \
            "[F] Product name does not matched in cart"
        assert selected_color in actual_color, \
            "[F] Product color does not matched in cart"
        assert selected_quantity == actual_quantity, \
            "[F] Product quantity does not matched in cart"
            
        cart_page.go_back()
        detail_page.go_back()

def test_id_007_click_side_menu(product_page, app_page):
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()

    for button_names in SideMenu.button_names:
        assert app_page.check_side_menu(button_names) is True, \
        f"{button_names} Side menu undisplayed"

def test_id_008_click_catalog_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    catalog_button = SideMenu.button_data["Catalog"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(catalog_button)

    actual_title_name = app_page.get_title_name()

    assert product_page.catalog_displayed() is True, \
        "[F] product page undisplayed"

    assert expected_title_name[0] == actual_title_name, \
        "[F] product page title is wrong"

def test_id_009_click_webview_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    webview_button = SideMenu.button_data["Webview"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(webview_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[1] == actual_title_name, \
        "[F] Webview page undisplayed"

def test_id_010_click_qr_scan_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    qr_scan_button = SideMenu.button_data["QR Scan"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(qr_scan_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[2] == actual_title_name, \
        "[F] QR Scan page undisplayed"

def test_id_011_click_geo_location_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    Geo_location_button = SideMenu.button_data["Geo Location"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(Geo_location_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[3] == actual_title_name, \
        "[F] Geo Location page undisplayed"

def test_id_012_click_drawing_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    drawing_button = SideMenu.button_data["Drawing"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)    

    app_page.open_side_menu()
    app_page.click_menu(drawing_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[4] == actual_title_name, \
        "[F] Drawing page undisplayed"

def test_id_013_click_about_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    about_button = SideMenu.button_data["About"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(about_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[5] == actual_title_name, \
        "[F] About page undisplayed"

def test_id_014_click_reset_button(
        product_page,
        app_page,
        detail_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]
    catalog_button = SideMenu.button_data["Catalog"]["locator_name"]
    reset_button = SideMenu.button_data["Reset"]["locator_name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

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

def test_id_015_click_biometric_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    biometric_button = SideMenu.button_data["Biometric"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(biometric_button)

    if app_page.alert_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[6] == actual_title_name or \
    expected_title_name[7] == actual_title_name, \
        "[F] Biometric page undisplayed"

def test_id_016_click_login_button(
        product_page,
        app_page,
        login_page
    ):
    expected_title_name = ContainerHeader.names
    login_button = SideMenu.button_data["Login"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(login_button)

    actual_title_name = login_page.get_title_name()

    assert expected_title_name[8] == actual_title_name, \
        "[F] login page undisplayed"

def test_id_017_click_logout_button(
        product_page,
        app_page,
        login_page
    ):
    expected_title_name = ContainerHeader.names
    login_button = SideMenu.button_data["Login"]["locator_name"]
    logout_button = SideMenu.button_data["Logout"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    username = AccountData.vaild_user["username"]
    password = AccountData.vaild_user["password"]

    app_page.open_side_menu()
    app_page.click_menu(login_button)

    login_page.login(username, password)

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(logout_button)

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    actual_title_name = login_page.get_title_name()

    assert expected_title_name[8] == actual_title_name, \
        "[F] Failed LogOut"

def test_id_018_click_api_calls_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    api_calls_button = SideMenu.button_data["API Calls"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(api_calls_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[9] == actual_title_name, \
        "[F] API calls page undisplayed"

def test_id_019_click_bot_video_button(product_page, app_page):
    expected_title_name = ContainerHeader.names
    bot_video_button = SideMenu.button_data["Bot Video"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.open_side_menu()
    app_page.click_menu(bot_video_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[10] == actual_title_name, \
        "[F] Bot video page undisplayed"

def test_id_020_click_cart_badge(
        product_page,
        app_page,
        cart_page
    ):
    expected_title_name = ContainerHeader.names
    product = ProductData.products_data[0]
    name = product["name"]
    
    card = product_page.find_product_card(name)
    product_page.click_product(card)

    app_page.click_cart_badge()
    actual_title_name = cart_page.get_title_name()

    assert actual_title_name == expected_title_name[11], \
    "[F] Cart page undisplayed"


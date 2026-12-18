import random

from data.testdata import (
    ProductData,
    SideMenu,
    ContainerHeader,
    AccountData,
)

def test_id_001_check_title_no_product(
        app_page,
        cart_page
    ):
    expect_title = ContainerHeader.names[11]
    app_page.click_cart_badge()

    assert cart_page.get_title_name() == expect_title, \
    "[F] Cart page title does not matched"

def test_id_002_click_go_shopping_button(
        app_page,
        product_page,
        cart_page
    ):
    expect_title = ContainerHeader.names[0]
    app_page.click_cart_badge()

    cart_page.click_go_shopping()

    actual_title = product_page.get_title_name()

    assert actual_title == expect_title, \
    "[F] Failed enter product page"
    f"expect : {expect_title}"
    f"actual : {actual_title}"


def test_id_003_check_title_exist_product_in_cart(
        product_page,
        detail_page,
        cart_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]
    expect_title = ContainerHeader.names[12]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    assert cart_page.get_title_name() == expect_title, \
    "[F] Cart page title does not matched"

def test_id_004_click_plus_minus_button(
        product_page,
        detail_page,
        cart_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]
    expected_quantity = 1

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    for _ in range(1, 10):
        cart_page.click_plus_button(name)
        expected_quantity += 1
        actual_quantity = cart_page.get_quantity()

        assert expected_quantity == actual_quantity, \
            "[F] actual quantity does not matched"

    for _ in range (10, 1, -1):
        cart_page.click_minus_button(name)
        expected_quantity -= 1
        actual_quantity = cart_page.get_quantity()

        assert expected_quantity == actual_quantity, \
            "[F] acutal quantity does not matched"

def test_id_005_check_total_amount(
        product_page,
        detail_page,
        cart_page
    ):
    expect_total_amount = 0

    for product in ProductData.products_data:
        name = product["name"]
        random_count = random.randint(1, 10)
        expect_total_amount += random_count

        card = product_page.find_product_card(name)
        product_page.click_product(card)

        for _ in range(random_count - 1):
            detail_page.click_plus_button()

        detail_page.click_add_cart()
        detail_page.go_to_cart()

        assert "Total:" == cart_page.get_total_title(), \
            "[F] Total title does not matched"

        actual_total_amount = cart_page.get_total_amount()

        if expect_total_amount == 1:
            assert actual_total_amount == f"{expect_total_amount} item", \
                "[F] Total amount does not matched"
            
        else:
            assert actual_total_amount == f"{expect_total_amount} items", \
                "[F] Total amount does not matched"

        cart_page.go_back()
        detail_page.go_back()
        
def test_id_006_check_total_price_click_atfer_add_cart(
        product_page,
        detail_page,
        cart_page
    ):
    expect_total = 0

    for product in ProductData.products_data:
        name = product["name"]
        price = product["price"]        
        random_count = random.randint(1,10)
        expect_total += (float(price) * random_count)

        card = product_page.find_product_card(name)
        product_page.click_product(card)

        detail_page.click_add_cart()
        detail_page.go_to_cart()
        
        for _ in range(random_count - 1):
            cart_page.click_plus_button(name)

        actual_price = cart_page.get_total_price()

        assert actual_price == round(expect_total, 2), \
            "[F] total price does not matched"

        cart_page.go_back()
        detail_page.go_back()

def test_id_007_check_total_price_click_before_add_cart(
        product_page,
        detail_page,
        cart_page
    ):
    expect_total = 0
        
    for product in ProductData.products_data:
        name = product["name"]
        price = product["price"]        
        random_count = random.randint(1,10)
        expect_total += (float(price) * random_count)

        card = product_page.find_product_card(name)
        product_page.click_product(card)

        for _ in range(random_count - 1):
            detail_page.click_plus_button()

        detail_page.click_add_cart()
        detail_page.go_to_cart()
        
        actual_price = cart_page.get_total_price()

        assert actual_price == round(expect_total, 2), \
            "[F] total price does not matched"

        cart_page.go_back()
        detail_page.go_back()

def test_id_008_remove_product_click_minus_button_only_one_product_in_cart(
        product_page,
        detail_page,
        cart_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]
    colors = product["colors"]
    expect_title = ContainerHeader.names[11]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_color_circle(colors[0])
    detail_page.click_add_cart()
    detail_page.go_to_cart()

    cart_page.click_minus_button(name)

    assert expect_title == cart_page.get_title_name(), \
        "[F] Failed remove"
    
def test_id_009_remove_product_click_minus_button_multiple_Products_in_cart(
        product_page,
        detail_page,
        cart_page
    ):
    random_count = random.randint(0, 5)

    for product in ProductData.products_data:
        name = product["name"]
        colors = product["colors"]

        card = product_page.find_product_card(name)
        product_page.click_product(card)

        detail_page.click_color_circle(colors[0])
        detail_page.click_add_cart()
        detail_page.go_back()

    detail_page.go_to_cart()

    target_product = ProductData.products_data[random_count]
    target_name = target_product["name"]

    cart_page.click_minus_button(target_name)
    down_search_result = cart_page.get_product_info("down", target_name, colors[0])

    if down_search_result is None:
        up_serch_result = cart_page.get_product_info("up", target_name, colors[0])

    assert up_serch_result is None, \
        "[F] Failed remove"

def test_id_010_remove_product_click_remove_button(
        product_page,
        detail_page,
        cart_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]
    random_count = random.randint(1, 10)
    expect_title = ContainerHeader.names[11]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    for _ in range(random_count - 1):
        detail_page.click_plus_button()

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    cart_page.click_remove_button()

    actual_title = cart_page.get_title_name()

    assert expect_title == actual_title, \
        "[F] Failed remove"

def test_id_011_check_review_star(
        product_page,
        detail_page,
        cart_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    for i in range(1, 6):
        review_star_status = cart_page.click_review_star(name, i)

        assert review_star_status is True, \
            f"[F] Review star not found : review_star_{i}"

def test_id_012_check_product_info_different_colors(
        product_page,
        detail_page,
        cart_page
    ):
    for product in ProductData.products_data:
        name = product["name"]
        colors = product["colors"]
        price = product["price"]
        
        card = product_page.find_product_card(name)
        product_page.click_product(card)

        for color in colors:
            detail_page.click_color_circle(color)
            detail_page.click_add_cart()
        
        detail_page.go_to_cart()

        for i in range(len(colors)):
            result = cart_page.get_product_info("down", name, colors[i])

            if result is None:
                assert False, "[F] Product not found"
            
            actual_name, actual_price, actual_color, actual_quantity = result

            assert name == actual_name, \
                "[F] Product name does not matched in cart"
            assert price == actual_price, \
                "[F] Product price does not matched in cart"
            assert colors[i] in actual_color, \
                "[F] Product color does not matched in cart"
            assert 1 == actual_quantity, \
                "[F] Product quantity does not matched in cart"
            
        cart_page.go_back()
        detail_page.go_back()

def test_id_013_check_cart_count_product_same_coditions(
        product_page,
        detail_page,
        cart_page
    ):
    for product in ProductData.products_data:
        name = product["name"]
        colors = product["colors"]
        sum = 0

        card = product_page.find_product_card(name)
        product_page.click_product(card)

        detail_page.click_color_circle(colors[0])

        for i in range(1, 10):
            detail_page.click_add_cart()
            detail_page.click_plus_button()
            sum += i

        detail_page.go_to_cart()

        result = cart_page.get_product_info("down", name, colors[0])

        if result is None:
            assert False, "[F] Product not found"

        actual_name, _, actual_color, actual_quantity = result

        assert name == actual_name, \
            "[F] Product name does not matched in cart"
        assert colors[0] in actual_color, \
            "[F] Product color does not matched in cart"
        assert sum == actual_quantity, \
            "[F] Product quantity does not matched in cart"

        cart_page.go_back()
        detail_page.go_back()
            
def test_id_014_check_cart_badge_count_product_same_conditions(
        product_page,
        detail_page,
        cart_page
    ):
    n = 1
    for product in ProductData.products_data:
        name = product["name"]
        
        card = product_page.find_product_card(name)
        product_page.click_product(card)

        for _ in range(1, 10):
            n += 1
            detail_page.click_plus_button()

        
        detail_page.click_add_cart()
        detail_page.go_to_cart()
        
        actual_cartbadge_count = cart_page.get_cart_badge_count()

        assert str(n) == actual_cartbadge_count, \
            "[F] cart badge count does not matched"
        
        n += 1

        cart_page.go_back()
        detail_page.go_back()

def test_id_015_click_proceed_to_checkout_button(
        product_page,
        detail_page,
        cart_page,
        login_page,
        checkout_page
    ):
    menu_name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.vaild_user["username"]
    pw = AccountData.vaild_user["password"]

    product = ProductData.products_data[0]
    name = product["name"]
    expect_title = ContainerHeader.names[13]

    login_page.enter_login_page(menu_name)
    login_page.login(id, pw)

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    cart_page.click_check_out_button()

    actual_title = checkout_page.get_title_name()

    assert expect_title == actual_title, \
        "[F] Failed enter check out page"

def test_id_016_click_side_menu(
        product_page,
        detail_page,
        app_page
    ):
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()

    for button_names in SideMenu.button_names:
        assert app_page.check_side_menu(button_names) is True, \
        f"{button_names} Side menu undisplayed"

def test_id_017_click_catalog_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    catalog_button = SideMenu.button_data["Catalog"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(catalog_button)

    actual_title_name = app_page.get_title_name()

    assert product_page.catalog_displayed() is True, \
        "[F] product page undisplayed"

    assert expected_title_name[0] == actual_title_name, \
        "[F] product page title is wrong"

def test_id_018_click_webview_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    webview_button = SideMenu.button_data["Webview"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(webview_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[1] == actual_title_name, \
        "[F] Webview page undisplayed"

def test_id_019_click_qr_scan_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    qr_scan_button = SideMenu.button_data["QR Scan"]["locator_name"]

    product = ProductData.products_data[0]
    name = product["name"]
    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(qr_scan_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[2] == actual_title_name, \
        "[F] QR Scan page undisplayed"

def test_id_020_click_geo_location_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    Geo_location_button = SideMenu.button_data["Geo Location"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(Geo_location_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[3] == actual_title_name, \
        "[F] Geo Location page undisplayed"

def test_id_021_click_drawing_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    drawing_button = SideMenu.button_data["Drawing"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)    

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(drawing_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[4] == actual_title_name, \
        "[F] Drawing page undisplayed"

def test_id_022_click_about_button(
        product_page, 
        detail_page, 
        app_page
    ):
    expected_title_name = ContainerHeader.names
    about_button = SideMenu.button_data["About"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(about_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[5] == actual_title_name, \
        "[F] About page undisplayed"

def test_id_023_click_reset_button(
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

    detail_page.click_add_cart()
    detail_page.go_to_cart()
    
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

def test_id_024_click_biometric_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    biometric_button = SideMenu.button_data["Biometric"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(biometric_button)

    if app_page.alert_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[6] == actual_title_name or \
    expected_title_name[7] == actual_title_name, \
        "[F] Biometric page undisplayed"

def test_id_025_click_login_button(
        product_page,
        detail_page,
        app_page,
        login_page
    ):
    expected_title_name = ContainerHeader.names
    login_button = SideMenu.button_data["Login"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(login_button)

    actual_title_name = login_page.get_title_name()

    assert expected_title_name[8] == actual_title_name, \
        "[F] login page undisplayed"

def test_id_026_click_logout_button(
        product_page,
        detail_page,
        app_page,
        login_page
    ):
    expected_title_name = ContainerHeader.names
    product = ProductData.products_data[0]
    name = product["name"]
    login_button = SideMenu.button_data["Login"]["locator_name"]
    logout_button = SideMenu.button_data["Logout"]["locator_name"]
    username = AccountData.vaild_user["username"]
    password = AccountData.vaild_user["password"]
    
    app_page.open_side_menu()
    app_page.click_menu(login_button)

    login_page.login(username, password)

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(logout_button)

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    actual_title_name = login_page.get_title_name()

    assert expected_title_name[8] == actual_title_name, \
        "[F] Failed LogOut"

def test_id_027_click_api_calls_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    api_calls_button = SideMenu.button_data["API Calls"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.open_side_menu()
    app_page.click_menu(api_calls_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[9] == actual_title_name, \
        "[F] API calls page undisplayed"

def test_id_028_click_bot_video_button(
        product_page,
        detail_page,
        app_page
    ):
    expected_title_name = ContainerHeader.names
    bot_video_button = SideMenu.button_data["Bot Video"]["locator_name"]
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()
    
    app_page.open_side_menu()
    app_page.click_menu(bot_video_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[10] == actual_title_name, \
        "[F] Bot video page undisplayed"

def test_id_029_click_cart_badge(
        product_page,
        detail_page,
        app_page,
        cart_page
    ):
    expected_title_name = ContainerHeader.names
    product = ProductData.products_data[0]
    name = product["name"]

    card = product_page.find_product_card(name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_to_cart()

    app_page.click_cart_badge()
    actual_title_name = cart_page.get_title_name()

    assert actual_title_name == expected_title_name[12], \
    "[F] Cart page undisplayed"
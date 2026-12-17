from data.testdata import (
    SideMenu,
    AccountData,
    ProductData,
    ContainerHeader,
    ErrorMessages,
)

def test_id_001_login_success(login_page):
    name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.vaild_user["username"]
    pw = AccountData.vaild_user["password"]

    login_page.enter_login_page(name)
    login_page.login(id, pw)
    login_page.enter_login_page(name)
    
    actual_result = login_page.get_title_name()

    assert actual_result != ContainerHeader.names[8], \
    "[F] login was failed"

def test_id_002_login_failed_id_not_matched(login_page):
    name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.wrong_id["username"]
    pw = AccountData.wrong_id["password"]
    
    login_page.enter_login_page(name)
    login_page.login(id, pw)

    target = ErrorMessages.login_error[1]
    expected_result = target["des"]

    actual_result = login_page.get_error_message(target["name"])

    assert actual_result == expected_result, \
    "[F] not match error message is wrong"

def test_id_003_login_failed_pw_not_matched(login_page):
    name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.wrong_pw["username"]
    pw = AccountData.wrong_pw["password"]
    
    login_page.enter_login_page(name)
    login_page.login(id, pw)

    target = ErrorMessages.login_error[1]
    expected_result = target["des"]

    actual_result = login_page.get_error_message(target["name"])

    assert actual_result == expected_result, \
    "[F] not match error message is wrong"

def test_id_004_login_blocked(login_page):
    name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.locked_user["username"]
    pw = AccountData.locked_user["password"]
    
    login_page.enter_login_page(name)
    login_page.login(id, pw)

    target = ErrorMessages.login_error[0]
    expected_result = target["des"]

    actual_result = login_page.get_error_message(target["name"])

    assert actual_result == expected_result, \
    "[F] locked user error message is wrong"

def test_id_005_login_username_is_empty(login_page):
    name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.username_empty["username"]
    pw = AccountData.username_empty["password"]
    
    login_page.enter_login_page(name)
    login_page.login(id, pw)

    target = ErrorMessages.login_error[2]
    expected_result = target["des"]

    actual_result = login_page.get_error_message(target["name"])

    assert actual_result == expected_result, \
    "[F] username empty error message is wrong"

def test_id_006_login_password_is_empty(login_page):
    name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.password_empty["username"]
    pw = AccountData.password_empty["password"]
    
    login_page.enter_login_page(name)
    login_page.login(id, pw)

    target = ErrorMessages.login_error[3]
    expected_result = target["des"]

    actual_result = login_page.get_error_message(target["name"])

    assert actual_result == expected_result, \
    "[F] password empty error message is wrong"

def test_id_007_click_side_menu(login_page, app_page):
    name = SideMenu.button_data["Login"]["locator_name"]
    login_page.enter_login_page(name)

    app_page.open_side_menu()

    for button_names in SideMenu.button_names:
        assert app_page.check_side_menu(button_names) is True, \
        f"{button_names} Side menu undisplayed"

def test_id_008_click_catalog_button(
        login_page,
        app_page,
        product_page
    ):
    expected_title_name = ContainerHeader.names
    catalog_button = SideMenu.button_data["Catalog"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(catalog_button)

    actual_title_name = app_page.get_title_name()

    assert product_page.catalog_displayed() is True, \
        "[F] product page undisplayed"

    assert expected_title_name[0] == actual_title_name, \
        "[F] product page title is wrong"

def test_id_009_click_webview_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    webview_button = SideMenu.button_data["Webview"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(webview_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[1] == actual_title_name, \
        "[F] Webview page undisplayed"

def test_id_010_click_qr_scan_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    qr_scan_button = SideMenu.button_data["QR Scan"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(qr_scan_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[2] == actual_title_name, \
        "[F] QR Scan page undisplayed"

def test_id_011_click_geo_location_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    Geo_location_button = SideMenu.button_data["Geo Location"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(Geo_location_button)

    if app_page.permission_message_is_displayed() is True:
        app_page.click_allow_button()

    if app_page.google_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[3] == actual_title_name, \
        "[F] Geo Location page undisplayed"

def test_id_012_click_drawing_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    drawing_button = SideMenu.button_data["Drawing"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(drawing_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[4] == actual_title_name, \
        "[F] Drawing page undisplayed"

def test_id_013_click_about_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    about_button = SideMenu.button_data["About"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(about_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[5] == actual_title_name, \
        "[F] About page undisplayed"

def test_id_014_click_reset_button(
        login_page,
        product_page,
        app_page,
        detail_page
    ):
    product = ProductData.products_data[0]
    product_name = product["name"]
    catalog_button = SideMenu.button_data["Catalog"]["locator_name"]
    reset_button = SideMenu.button_data["Reset"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(catalog_button)

    card = product_page.find_product_card(product_name)
    product_page.click_product(card)

    detail_page.click_add_cart()
    detail_page.go_back()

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

def test_id_015_click_biometric_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    biometric_button = SideMenu.button_data["Biometric"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(biometric_button)

    if app_page.alert_message_is_displayed() is True:
        app_page.click_agree_button()

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[6] == actual_title_name or \
    expected_title_name[7] == actual_title_name, \
        "[F] Biometric page undisplayed"

def test_id_016_click_logout_button(app_page, login_page):
    expected_title_name = ContainerHeader.names
    name = SideMenu.button_data["Login"]["locator_name"]
    logout_button = SideMenu.button_data["Logout"]["locator_name"]

    username = AccountData.vaild_user["username"]
    password = AccountData.vaild_user["password"]


    login_page.enter_login_page(name)
    login_page.login(username, password)

    app_page.open_side_menu()
    app_page.click_menu(logout_button)

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    if app_page.alert_message_is_displayed():
        app_page.click_agree_button()

    actual_title_name = login_page.get_title_name()

    assert expected_title_name[8] == actual_title_name, \
        "[F] Failed LogOut"

def test_id_017_click_api_calls_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    api_calls_button = SideMenu.button_data["API Calls"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(api_calls_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[9] == actual_title_name, \
        "[F] API calls page undisplayed"

def test_id_018_click_bot_video_button(login_page, app_page):
    expected_title_name = ContainerHeader.names
    bot_video_button = SideMenu.button_data["Bot Video"]["locator_name"]
    name = SideMenu.button_data["Login"]["locator_name"]

    login_page.enter_login_page(name)
    app_page.open_side_menu()
    app_page.click_menu(bot_video_button)

    actual_title_name = app_page.get_title_name()

    assert expected_title_name[10] == actual_title_name, \
        "[F] Bot video page undisplayed"

def test_id_019_click_cart_badge(
        app_page,
        cart_page,
        login_page
    ):
    expected_title_name = ContainerHeader.names
    name = SideMenu.button_data["Login"]["locator_name"]
    id = AccountData.vaild_user["username"]
    pw = AccountData.vaild_user["password"]

    login_page.enter_login_page(name)
    login_page.login(id, pw)
    login_page.enter_login_page(name)
    
    app_page.click_cart_badge()

    actual_title_name = cart_page.get_title_name()

    assert actual_title_name == expected_title_name[11], \
    "[F] Cart page undisplayed"
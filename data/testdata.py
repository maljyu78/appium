class AccountData:
    vaild_user = {
        "username": "bob@example.com",
        "password": "10203040"
    }

    wrong_id = {
        "username": "bpb@example.com",
        "password": "10203040"
    }

    wrong_pw = {
        "username": "bob@example.com",
        "password": "10203050"
    }

    locked_user = {
        "username": "alice@example.com",
        "password": "10203040"
    }

    username_empty = {
        "username": "",
        "password": "10203040"
    }

    password_empty = {
        "username": "bpb@example.com",
        "password": ""
    }

class ProductData:
    products_data = [
        {"id": "backpack",
         "name": "Sauce Labs Backpack",
         "price": "29.99",
         "des": "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection.",
         "colors" : ["red", "blue", "gray", "black"]
        },

        {"id": "bike_light",
         "name": "Sauce Labs Bike Light",
         "price": "9.99",
         "des": "A red light isn't the desired state in testing but it sure helps when riding your bike at night. Water-resistant with 3 lighting modes, 1 AAA battery included.",
         "colors" : ["black"]
        },

        {"id": "bolt_tshirt",
         "name": "Sauce Labs Bolt T-Shirt",
         "price": "15.99",
         "des": "Get your testing superhero on with the Sauce Labs bolt T-shirt. From American Apparel, 100% ringspun combed cotton, heather gray with red bolt.",
         "colors" : ["black"]
        },

        {"id": "fleece_jacket",
         "name": "Sauce Labs Fleece Jacket",
         "price": "49.99",
         "des": "It's not every day that you come across a midweight quarter-zip fleece jacket capable of handling everything from a relaxing day outdoors to a busy day at the office.",
         "colors" : ["gray"]
        },

        {"id": "onesie",
         "name": "Sauce Labs Onesie",
         "price": "7.99",
         "des": "Rib snap infant onesie for the junior automation engineer in development. Reinforced 3-snap bottom closure, two-needle hemmed sleeved and bottom won't unravel.",
         "colors" : ["black", "gray", "red"]
        },

        {"id": "red_tshirt",
         "name": "Test.allTheThings() T-Shirt",
         "price": "15.99",
         "des": "This classic Sauce Labs t-shirt is perfect to wear when cozying up to your keyboard to automate a few tests. Super-soft and comfy ringspun combed cotton.",
         "colors" : ["black", "gray", "red"]
        },
    ]
    
class SortMenu:
    button_names = [
        "name_asc",
        "name_desc",
        "price_asc",
        "price_desc"
    ]

class SideMenu:
    button_names = [
        {"name": "Catalog", "locator_name": "menu_catalog"},
        {"name": "Webview", "locator_name": "menu_webview"},
        {"name": "QR Scan", "locator_name": "menu_qr_scan"},
        {"name": "Geo Location", "locator_name": "menu_geo_location"},
        {"name": "Drawing", "locator_name": "menu_drawing"},
        {"name": "About", "locator_name": "menu_about"},
        {"name": "Reset", "locator_name": "menu_reset_app_state"},
        {"name": "Biometric", "locator_name": "menu_biometric"},
        {"name": "Login", "locator_name": "menu_login"},
        {"name": "Logout", "locator_name": "menu_logout"},
        {"name": "API Calls", "locator_name": "menu_api_calls"},
        {"name": "Bot Video", "locator_name": "menu_sauce_bot_video"},
    ]
    button_data = {
        button["name"]: button
        for button in button_names
    }

class ContainerHeader:
    names = [
        "Products",
        "Webview",
        "QR Code Scanner",
        "Geo Location",
        "Drawing",
        "About",
        "FingerPrint",
        "FaceID",
        "Login",
        "API calls",
        "SauceBot - The Beginning",
        "No Items",
        "My Cart",
        "Checkout"
    ]

class ErrorMessages:
    login_error = [
    {"name": "generic_error", 
     "des": "Sorry, this user has been locked out."},

    {"name": "not_match", 
     "des": "Provided credentials do not match any user in this service."},

    {"name": "username_empty", 
     "des": "Username is required"},

    {"name": "password_empty", 
     "des": "Password is required"},
    ]

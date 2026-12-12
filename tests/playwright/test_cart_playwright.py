from playwright.sync_api import expect


def test_product_appears_in_cart(inventory_page):

    inventory_page.add_product_to_cart("sauce-labs-bike-light")

    expect(inventory_page.badge_cart).to_have_text("1")

    cart_page = inventory_page.go_to_cart()

    expect(cart_page.product_name).to_have_text(["Sauce Labs Bike Light"])


def test_two_products_appear_in_cart(inventory_page):

    inventory_page.add_product_to_cart("sauce-labs-bike-light")

    inventory_page.add_product_to_cart("sauce-labs-bolt-t-shirt")

    expect(inventory_page.badge_cart).to_have_text("2")

    cart_page = inventory_page.go_to_cart()

    expect(cart_page.product_name).to_have_text(
        ["Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
    )

from playwright.sync_api import expect


def test_add_to_cart(inventory_page):

    inventory_page.add_product_to_cart("sauce-labs-bike-light")

    expect(inventory_page.badge_cart).to_have_text("1")


def test_add_two_products_to_cart(inventory_page):

    inventory_page.add_product_to_cart("sauce-labs-bike-light")

    inventory_page.add_product_to_cart("sauce-labs-bolt-t-shirt")

    expect(inventory_page.badge_cart).to_have_text("2")


def test_remove_product_from_cart(inventory_page):

    inventory_page.add_product_to_cart("sauce-labs-bike-light")

    expect(inventory_page.badge_cart).to_have_text("1")

    inventory_page.remove_product_from_cart("sauce-labs-bike-light")

    expect(inventory_page.badge_cart).to_be_hidden()

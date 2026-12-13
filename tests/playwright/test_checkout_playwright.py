from playwright.sync_api import expect


def test_checkout_with_valid_info(inventory_page):

    inventory_page.add_product_to_cart("sauce-labs-bike-light")

    inventory_page.add_product_to_cart("sauce-labs-bolt-t-shirt")

    cart_page = inventory_page.go_to_cart()

    checkout_page = cart_page.go_to_checkout()

    checkout_page.fill_information("Test", "Test 2", "232")

    checkout_overview_page = checkout_page.go_to_checkout_overview()

    expect(checkout_overview_page.product_name).to_have_text(
        ["Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"]
    )

    checkout_complete_page = checkout_overview_page.go_to_checkout_complete()

    expect(checkout_complete_page.complete_header).to_have_text(
        "Thank you for your order!"
    )

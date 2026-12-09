from playwright.sync_api import expect
class ProductPage:
    def __init__(self, page):
        self.page = page
        self.product = page.locator(".inventory_item") 

    def add_product_to_cart(self):
        product = self.product.filter(has_text = "Sauce Labs Backpack")
        add_to_cart = product.get_by_role("button", name = "Add to cart")
        add_to_cart.click()
        expect(product.get_by_role("button", name="Remove")).to_be_visible()

    
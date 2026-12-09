from pages.products_page import ProductPage

def test_add_to_cart(logged_in_user):
    result = ProductPage(logged_in_user)
    result.add_product_to_cart()
    
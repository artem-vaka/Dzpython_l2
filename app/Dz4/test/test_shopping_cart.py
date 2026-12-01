from app.shopping_cart import Product


def test_cart_has_one_default_product(cart_with_default_product):
    assert len(cart_with_default_product.items) == 1


def test_cart_contains_default_product(cart_with_default_product, default_product):
    assert default_product in cart_with_default_product.items


def test_add_second_product(cart_with_default_product):
    second = Product(name="Bread", price=30)
    cart_with_default_product.add_product(second)
    assert len(cart_with_default_product.items) == 2
    assert cart_with_default_product.total() == 80


def test_remove_default_product(cart_with_default_product, default_product):
    cart_with_default_product.remove_product(default_product)
    assert len(cart_with_default_product.items) == 0

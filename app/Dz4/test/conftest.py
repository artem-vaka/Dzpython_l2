import pytest
from app.shopping_cart import Product, ShoppingCart


@pytest.fixture(scope="function")
def default_product():
    return Product(name="Milk", price=50)


@pytest.fixture(scope="function")
def cart_with_default_product(default_product):

    cart = ShoppingCart()
    cart.add_product(default_product)
    return cart

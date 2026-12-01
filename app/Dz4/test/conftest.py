import pytest
from app.shopping_cart import Product, ShoppingCart


@pytest.fixture(scope="function")
def default_product():
    """Фікстура 1: дефолтний товар в кошику. Таймкод уроку 00:53:36."""
    return Product(name="Milk", price=50)


@pytest.fixture(scope="function")
def cart_with_default_product(default_product):
    """Фікстура 2: кошик (ShoppingCart) з одним дефолтним товаром.
    Використовує першу фікстуру як аргумент. Урок 00:20:42 - 00:23:31.
    """
    cart = ShoppingCart()
    cart.add_product(default_product)
    return cart

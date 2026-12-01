"""ShoppingCart + Product - база для ДЗ (скопійовано з логіки ДЗ3)."""

class Product:
    def __init__(self, name: str, price: float):
        if price < 0:
            raise ValueError("price cannot be negative")
        self.name = name
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name == other.name and self.price == other.price

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price!r})"


class ShoppingCart:
    def __init__(self):
        self.items: list[Product] = []

    def add_product(self, product: Product):
        self.items.append(product)

    def remove_product(self, product: Product):
        self.items.remove(product)

    def total(self) -> float:
        return sum(p.price for p in self.items)

    def __len__(self):
        return len(self.items)

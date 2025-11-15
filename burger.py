# burger.py
from typing import List

from bun import Bun
from ingredient import Ingredient


class Burger:
    """Модель бургера."""

    def __init__(self):
        self.bun: Bun | None = None
        self.ingredients: List[Ingredient] = []

    def set_buns(self, bun: Bun) -> None:
        self.bun = bun

    def add_ingredient(self, ingredient: Ingredient) -> None:
        self.ingredients.append(ingredient)

    def remove_ingredient(self, index: int) -> None:
        self.ingredients.pop(index)

    def move_ingredient(self, index: int, new_index: int) -> None:
        ingredient = self.ingredients.pop(index)
        self.ingredients.insert(new_index, ingredient)

    def get_price(self) -> float:
        price: float = 0

        # цена булки * 2 (верх + низ)
        price += self.bun.get_price() * 2

        # плюс все ингредиенты
        for ingredient in self.ingredients:
            price += ingredient.get_price()

        return price

    def get_receipt(self) -> str:
        # верхняя булка
        receipt: List[str] = [f"(==== {self.bun.get_name()} ====)"]

        # ингредиенты
        for ingredient in self.ingredients:
            receipt.append(
                f"= {str(ingredient.get_type()).lower()} {ingredient.get_name()} ="
            )

        # нижняя булка + цена
        receipt.append(f"(==== {self.bun.get_name()} ====)\n")
        receipt.append(f"Price: {self.get_price()}")

        return "\n".join(receipt)

from unittest.mock import Mock

import pytest

from bun import Bun
from burger import Burger
from ingredient import Ingredient
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestBurger:
    def test_set_buns_sets_bun_instance(self):
        burger = Burger()
        bun = Bun("black bun", 100)

        burger.set_buns(bun)

        assert burger.bun is bun

    def test_add_ingredient_appends_to_list(self):
        burger = Burger()
        burger.set_buns(Bun("black bun", 100))

        ingredient = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)

        burger.add_ingredient(ingredient)

        assert burger.ingredients == [ingredient]

    def test_remove_ingredient_removes_by_index(self):
        burger = Burger()
        burger.set_buns(Bun("white bun", 200))

        ing1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ing2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)
        ing3 = Ingredient(INGREDIENT_TYPE_SAUCE, "sour cream", 150)

        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.add_ingredient(ing3)

        burger.remove_ingredient(1)

        assert burger.ingredients == [ing1, ing3]

    def test_move_ingredient_changes_order(self):
        burger = Burger()
        burger.set_buns(Bun("white bun", 200))

        ing1 = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        ing2 = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 200)
        ing3 = Ingredient(INGREDIENT_TYPE_SAUCE, "sour cream", 150)

        burger.add_ingredient(ing1)
        burger.add_ingredient(ing2)
        burger.add_ingredient(ing3)

        burger.move_ingredient(0, 2)

        assert burger.ingredients == [ing2, ing3, ing1]

    @pytest.mark.parametrize(
        "bun_price, ingredient_prices, expected_total",
        [
            (100, [], 200),
            (100, [50, 50], 300),
            (200, [100, 200, 300], 1000),
        ],
    )
    def test_get_price_calculates_total_cost(
        self, bun_price, ingredient_prices, expected_total
    ):
        burger = Burger()

        bun_mock = Mock(spec=Bun)
        bun_mock.get_price.return_value = bun_price
        bun_mock.get_name.return_value = "test bun"
        burger.set_buns(bun_mock)

        for price in ingredient_prices:
            ingredient_mock = Mock(spec=Ingredient)
            ingredient_mock.get_price.return_value = price
            ingredient_mock.get_type.return_value = INGREDIENT_TYPE_SAUCE
            ingredient_mock.get_name.return_value = "test ingredient"
            burger.add_ingredient(ingredient_mock)

        assert burger.get_price() == expected_total

    def test_get_receipt_returns_full_receipt_text(self):
        burger = Burger()
        bun = Bun("white bun", 200)
        burger.set_buns(bun)

        sauce = Ingredient(INGREDIENT_TYPE_SAUCE, "hot sauce", 100)
        filling = Ingredient(INGREDIENT_TYPE_FILLING, "cutlet", 100)

        burger.add_ingredient(sauce)
        burger.add_ingredient(filling)

        receipt = burger.get_receipt()

        expected_price = bun.get_price() * 2 + sauce.get_price() + filling.get_price()
        expected_receipt = (
            f"(==== {bun.get_name()} ====)\n"
            f"= {sauce.get_type().lower()} {sauce.get_name()} =\n"
            f"= {filling.get_type().lower()} {filling.get_name()} =\n"
            f"(==== {bun.get_name()} ====)\n"
            "\n"
            f"Price: {expected_price}"
        )

        assert receipt == expected_receipt

from database import Database
from ingredient_types import INGREDIENT_TYPE_SAUCE, INGREDIENT_TYPE_FILLING


class TestDatabase:
    def test_available_buns_returns_all_defined_buns(self):
        database = Database()

        buns = database.available_buns()

        assert len(buns) == 3
        assert [bun.get_name() for bun in buns] == ["black bun", "white bun", "red bun"]
        assert [bun.get_price() for bun in buns] == [100, 200, 300]

    def test_available_ingredients_returns_sauces_and_fillings(self):
        database = Database()

        ingredients = database.available_ingredients()

        assert len(ingredients) == 6

        types = [ingredient.get_type() for ingredient in ingredients]
        assert types.count(INGREDIENT_TYPE_SAUCE) == 3
        assert types.count(INGREDIENT_TYPE_FILLING) == 3

from unittest.mock import mock_open
from unittest.mock import patch

from src.models import Category
from src.utils import load_categories_from_json


def test_creates_categories():
    """Проверяем что создаются объекты Category"""
    fake_json = '[{"name": "Телефоны", "products": []}]'
    with patch("builtins.open", mock_open(read_data=fake_json)):
        categories = load_categories_from_json("test.json")
    assert isinstance(categories[0], Category)
    assert categories[0].name == "Телефоны"

import unittest
from unittest.mock import patch

from fastapi import Response

from app.api.product_catalog import get_products


class ProductCatalogTests(unittest.TestCase):
    def test_returns_dummy_products(self):
        dummy_products = [{"id": 42, "name": "Dummy Product", "price": 12.5}]
        response = Response(status_code=201)

        with patch("app.api.product_catalog.products", dummy_products):
            result = get_products(response)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(result, {"products": dummy_products})

    def test_returns_empty_product_list(self):
        response = Response()

        with patch("app.api.product_catalog.products", []):
            result = get_products(response)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(result, {"products": []})

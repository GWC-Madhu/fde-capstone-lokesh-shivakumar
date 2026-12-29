import os
import secrets
import unittest
from fastapi.testclient import TestClient
import main


class TestProductAPI(unittest.TestCase):
    def setUp(self):
        main.products.clear()
        main.next_id = 1
        key = secrets.token_hex(16)
        os.environ["PRODUCT_API_KEY"] = key
        self.headers = {"X-API-Key": key}
        self.client = TestClient(main.app)
        self.product = {"name": "Keyboard", "category": "Electronics", "price": 500, "quantity": 10}

    def tearDown(self):
        os.environ.pop("PRODUCT_API_KEY", None)
        self.client.close()

    def test_crud(self):
        c, h = self.client, self.headers
        r = c.post("/products", json=self.product, headers=h)
        self.assertEqual(r.status_code, 201)
        i = r.json()["id"]
        self.assertEqual(c.get(f"/products/{i}", headers=h).json()["name"], "Keyboard")
        self.assertEqual(len(c.get("/products?category=Electronics", headers=h).json()), 1)
        self.assertEqual(c.get("/products?category=Food", headers=h).json(), [])
        r = c.put(f"/products/{i}", json={**self.product, "price": 600}, headers=h)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()["price"], 600)
        self.assertEqual(c.delete(f"/products/{i}", headers=h).status_code, 204)
        self.assertEqual(c.get(f"/products/{i}", headers=h).status_code, 404)

    def test_validation(self):
        for change in ({"price": -1}, {"quantity": -1}, {"name": ""}):
            self.assertEqual(self.client.post("/products", json={**self.product, **change}, headers=self.headers).status_code, 422)
        self.assertEqual(self.client.get("/products/abc", headers=self.headers).status_code, 422)

    def test_auth(self):
        self.assertEqual(self.client.get("/products").status_code, 401)
        self.assertEqual(self.client.get("/products", headers={"X-API-Key": "wrong"}).status_code, 401)
        os.environ.pop("PRODUCT_API_KEY")
        self.assertEqual(self.client.get("/products", headers=self.headers).status_code, 503)

    def test_cors(self):
        r = self.client.options("/products", headers={"Origin": "http://localhost:3000", "Access-Control-Request-Method": "POST", "Access-Control-Request-Headers": "x-api-key"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.headers["access-control-allow-origin"], "http://localhost:3000")

    def test_missing_product(self):
        self.assertEqual(self.client.put("/products/99", json=self.product, headers=self.headers).status_code, 404)
        self.assertEqual(self.client.delete("/products/99", headers=self.headers).status_code, 404)


if __name__ == "__main__":
    unittest.main()

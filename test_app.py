import os
import tempfile
import unittest

from app import app

DATA = {"author": "Иванов И. И.", "room": "А-101", "device": "Принтер", "priority": "Высокий",
        "status": "Новая", "description": "Не печатает"}


class AppTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        os.environ["DB_PATH"] = os.path.join(self.folder.name, "test.db")
        self.client = app.test_client()

    def tearDown(self):
        self.folder.cleanup()

    def test_create_edit_delete(self):
        self.client.post("/new", data=DATA)
        self.assertIn("Иванов", self.client.get("/list").text)
        self.client.post("/1/edit", data={**DATA, "status": "Выполнена"})
        self.assertIn("Выполнена", self.client.get("/1").text)
        self.client.post("/1/delete")
        self.assertEqual(self.client.get("/1").status_code, 404)

    def test_wrong_data_is_not_saved(self):
        self.client.post("/new", data={**DATA, "author": " "})
        self.client.post("/new", data={**DATA, "device": "Чайник"})
        self.assertIn("Заявок пока нет", self.client.get("/list").text)

    def test_html_is_escaped(self):
        self.client.post("/new", data={**DATA, "author": "<script>x</script>"})
        self.assertNotIn("<script>x", self.client.get("/list").text)

    def test_health(self):
        self.assertEqual(self.client.get("/health").json, {"status": "ok"})


if __name__ == "__main__":
    unittest.main()

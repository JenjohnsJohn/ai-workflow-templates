import unittest
import app


class Tests(unittest.TestCase):
    def test_budget(self):
        rows = [("a", 0.9), ("b",0.3), ("c",0.2)]
        self.assertEqual(app.plan(rows,1), {"review":["b"],"defer":["c"],"draft":["a"]})
        self.assertEqual(app.plan(rows,0)["defer"], ["b","c"])
        with self.assertRaises(ValueError):
            app.plan([("x",float("nan"))],1)

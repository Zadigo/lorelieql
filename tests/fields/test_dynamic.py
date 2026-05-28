import unittest

from lorelieql.fields.dynamic import Dynamic
from lorelieql.fields.scalars import String


class TestDynamic(unittest.TestCase):
    def test_dynamic(self):
        dynamic = Dynamic(lambda: String)

        self.assertEqual(dynamic._get_type(), String)
        self.assertEqual(str(dynamic._get_type()), "String")

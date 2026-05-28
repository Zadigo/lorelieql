import unittest

from lorelieql.fields.arguments import Argument
from lorelieql.fields.scalars import Integer, Scalar, String
from lorelieql.utils.base import ObjectTypesEnum


class TestScalar(unittest.TestCase):
    def test_value_resolution(self):
        result = Scalar.parse_value("test")
        self.assertEqual(result, "test")
        self.assertEqual(Scalar.creation_counter, 1)
        self.assertEqual(Scalar.internal_type, ObjectTypesEnum.SCALAR)

    def test_internal_type_other_scalar(self):
        self.assertEqual(Integer.internal_type, ObjectTypesEnum.SCALAR)

    def test_instance(self):
        instance = Scalar()
        self.assertIsInstance(instance, Scalar)

    def test_args_and_kwargs(self):
        instance = Scalar(
            Argument(String),
            name=Argument(String)
        )

        self.assertEqual(len(instance.args), 1)
        self.assertIn("name", instance.kwargs)

    def test_parse_literal(self):
        with self.assertRaises(NotImplementedError):
            Scalar.parse_literal(None)

import unittest

from lorelieql.fields.objecttypes import ObjectType
from lorelieql.fields.scalars import String
from lorelieql.fields.structures import List
from lorelieql.schema import Schema


class TestStructures(unittest.TestCase):
    def test_list_structure(self):
        class User(ObjectType):
            name = String()

        class Query(ObjectType):
            users = List(User)

            def resolve_users(self, info):
                return [{'name': 'Alice'}, {'name': 'Bob'}]

        schema = Schema(query=Query)
        schema.execute("""query { users { name } }""")

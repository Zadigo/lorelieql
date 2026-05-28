from lorelieql.fields.interface import ObjectType, Interface
from lorelieql.fields.scalars import String, Integer, Boolean
from lorelieql.fields.base import Field
from lorelieql import Schema
import unittest
from lorelieql.fields.structures import List


class JobsInterface(Interface):
    title = String()
    salary = Integer()

    def resolve_title(self, info):
        return "Software Engineer"

    def resolve_salary(self, info):
        return 100000


class UserProfile(ObjectType):
    website = String()

    def resolve_website(self, info):
        return "https://example.com/profile"


class UserMutation(ObjectType):
    pass


class User(ObjectType):
    name = String()
    age = Integer()
    location = Field(String, is_usa=Boolean())
    # FIXME: TypeError: Field.__init__() takes 2 positional arguments but 3 were given
    scores = List(Integer)
    profile = Field(UserProfile)
    # school = NonNull(String)

    class Meta:
        interfaces = (JobsInterface,)

    def resolve_name(self, info):
        return "Alice"

    def resolve_age(self, info):
        return 30

    # def resolve_profile(self, info):
    #     return UserProfile()

    def resolve_location(self, info, is_usa):
        return "USA" if is_usa else "Unknown"

    def resolve_scores(self, info):
        return [85, 90, 95]


class TestImplemenation(unittest.TestCase):
    def setUp(self):
        self.schema = Schema(query=User)

    def test_execute(self):
        result = self.schema.execute('''
            query {
                name
                age
                title
                salary
                profile {
                    website
                }
            }
        ''')
        self.assertIsNone(result.errors)
        self.assertIn('name', result.data, result.data)
        print(result.data)

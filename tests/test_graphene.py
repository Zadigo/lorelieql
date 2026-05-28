from graphene import String, Int, ObjectType, Schema, Interface, Field, Boolean
import unittest


class JobsInterface(Interface):
    title = String()
    salary = Int()

    def resolve_title(self, info):
        return "Software Engineer"

    def resolve_salary(self, info):
        return 100000


class UserProfile(ObjectType):
    website = String()

    def resolve_website(self, info):
        return "https://example.com/profile"


class User(ObjectType):
    name = String()
    age = Int()
    location = Field(String, is_usa=Boolean())
    profile = Field(UserProfile)

    class Meta:
        # Merges the fields from JobsInterface
        # into User
        interfaces = (JobsInterface,)

    def resolve_name(self, info):
        return "Alice"

    def resolve_age(self, info):
        return 30

    def resolve_profile(self, info):
        return UserProfile()
    
    def resolve_location(self, info, is_usa):
        return "USA" if is_usa else "Unknown"


class TestGraphene(unittest.TestCase):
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

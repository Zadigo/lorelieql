from typing import Any

from graphql import (GraphQLEnumType, GraphQLInputObjectType,
                     GraphQLInterfaceType, GraphQLObjectType,
                     GraphQLScalarType)

from lorelieql.typings import TypeGraphQlTypes


class LorelieGraphQlTypeMixin:
    def __init__(self, name: str, lorelie_type: type[TypeGraphQlTypes], *args: Any, **kwargs: Any):
        self.lorelie_type = lorelie_type
        super().__init__(name, *args, **kwargs)


class LorelieGraphqlObjectType(LorelieGraphQlTypeMixin, GraphQLObjectType):
    """Extends GraphQLObjectType with the related Lorelie type"""


class LorelieGraphqlScalarType(LorelieGraphQlTypeMixin, GraphQLScalarType):
    """Extends GraphQLScalarType with the related Lorelie type"""


class LorelieEnumType(LorelieGraphQlTypeMixin, GraphQLEnumType):
    """Extends GraphQLEnumType with the related Lorelie type"""


class LorelieInputObjectType(LorelieGraphQlTypeMixin, GraphQLInputObjectType):
    """Extends GraphQLInputObjectType with the related Lorelie type"""


class LorelieInterfaceType(LorelieGraphQlTypeMixin, GraphQLInterfaceType):
    """Extends GraphQLInterfaceType with the related Lorelie type"""

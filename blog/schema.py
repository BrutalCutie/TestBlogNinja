from ninja import Schema


class CategorySchema(Schema):
    id: int
    name: str


class ArticleSchema(Schema):
    title: str
    text: str
    category: CategorySchema


class ArticleSchemaGet(Schema):
    id: int
    title: str
    text: str
    category: CategorySchema

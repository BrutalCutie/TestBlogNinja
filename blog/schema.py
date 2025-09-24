from typing import Optional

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


class ArticleUpdateSchema(Schema):
    title: Optional[str] = None
    text: Optional[str] = None
    category: Optional[int] = None

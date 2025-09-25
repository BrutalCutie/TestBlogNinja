from datetime import datetime
from typing import Optional

from ninja import Schema


class CategorySchema(Schema):
    id: int
    name: str


class ArticleSchema(Schema):
    title: str
    text: str
    category: int


class ArticleCommentariesSchema(Schema):
    text: str


class ArticleWithCommentsSchema(Schema):
    id: int
    title: str
    text: str
    category: CategorySchema
    commentary_set: list[ArticleCommentariesSchema]


class ArticleGetSchema(Schema):
    id: int
    title: str
    text: str
    category: CategorySchema


class ArticleUpdateSchema(Schema):
    title: Optional[str] = None
    text: Optional[str] = None
    category: Optional[int] = None


class CommentarySchema(Schema):
    article: int
    text: str


class CommentaryArticleSchema(Schema):
    id: int
    title: str
    text: str


class CommentaryGetSchema(Schema):
    id: int
    text: str
    created_at: datetime
    updated_at: datetime
    article: CommentaryArticleSchema


class CommentaryUpdateSchema(Schema):
    text: Optional[str] = None

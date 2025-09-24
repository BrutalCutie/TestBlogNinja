from typing import Optional

from ninja import Router, Schema
from ninja.errors import HttpError
from ninja_jwt.authentication import JWTAuth

from config.custom_errors import NotAuthorPermissionsError
from .models import Article, Commentary, Category
from .schema import ArticleSchema, ArticleSchemaGet, ArticleUpdateSchema
from django.shortcuts import get_object_or_404


router = Router()


# C
@router.post("/articles", response={201: ArticleSchema}, auth=JWTAuth())
def article_create(request, article: ArticleSchema):
    article_category = get_object_or_404(Category, pk=article.category)
    Article.objects.create(
        title=article.title,
        text=article.text,
        category=article_category,
        author=request.user
    )
    return article


# R
@router.get("/articles/{article_id}", response=ArticleSchemaGet, auth=JWTAuth())
def article_retrieve(request, article_id: int):
    return get_object_or_404(Article, id=article_id)


@router.get('/articles', response=list[ArticleSchemaGet], auth=JWTAuth())
def articles_list(request):
    return Article.objects.select_related('category').all()


# U
@router.put("/articles/{article_id}", response=ArticleSchemaGet, auth=JWTAuth())
def article_update(request, article_id: int, data: ArticleUpdateSchema):
    article = get_object_or_404(Article, id=article_id)

    if article.author != request.user:
        raise NotAuthorPermissionsError

    update_data = data.dict(exclude_unset=True)  # Только переданные поля

    if 'category' in update_data:
        update_data['category'] = get_object_or_404(Category, id=update_data['category'])

    for attr, value in update_data.items():
        if hasattr(article, attr):
            setattr(article, attr, value)

    article.save()
    return article


# D
@router.delete("/articles/{article_id}", auth=JWTAuth())
def article_delete(request, article_id: int):
    article = get_object_or_404(Article, id=article_id)
    if article.author != request.user:
        raise NotAuthorPermissionsError
    article.delete()

    return {"result": True, "details": "Статья удалена"}

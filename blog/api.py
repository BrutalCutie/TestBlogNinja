import logging

from ninja import Router
from ninja_jwt.authentication import JWTAuth
from config.utils import get_url_path
from config.custom_errors import NotAuthorPermissionsError
from .models import Article, Commentary, Category
from .schema import ArticleSchema, ArticleGetSchema, ArticleUpdateSchema, CommentaryGetSchema, CommentarySchema, \
    CommentaryUpdateSchema, ArticleWithCommentsSchema
from django.shortcuts import get_object_or_404


logging.basicConfig(level=logging.INFO)

router = Router()

# чтобы изменять ключевые пути в "один клик"
ARTICLE_URL_PATH = "articles"
ARTICLE_TAG = [ARTICLE_URL_PATH.title()]
COMMENTARY_URL_PATH = "commentaries"
COMMENTARY_TAG = [COMMENTARY_URL_PATH.title()]


# ====================================
# CRUD Статей


# C
@router.post(get_url_path(ARTICLE_URL_PATH), response={201: ArticleSchema}, auth=JWTAuth(), tags=ARTICLE_TAG)
def article_create(request, article: ArticleSchema):
    article_category = get_object_or_404(Category, pk=article.category)
    Article.objects.create(
        title=article.title,
        text=article.text,
        category=article_category,
        author=request.user
    )
    logging.info(f"Пользователь {request.user} создаёт статью {article}")

    return article


# R
@router.get(get_url_path(ARTICLE_URL_PATH, "{article_id}"), response=ArticleWithCommentsSchema, tags=ARTICLE_TAG)
def article_retrieve(request, article_id: int):
    return get_object_or_404(Article, id=article_id)


@router.get(get_url_path(ARTICLE_URL_PATH), response=list[ArticleGetSchema], tags=ARTICLE_TAG)
def articles_list(request):
    return Article.objects.select_related('category').prefetch_related("commentary_set").all()


# U
@router.put(get_url_path(ARTICLE_URL_PATH, "{article_id}"), response=ArticleGetSchema, auth=JWTAuth(), tags=ARTICLE_TAG)
def article_update(request, article_id: int, data: ArticleUpdateSchema):
    article = get_object_or_404(Article, id=article_id)

    if article.author != request.user:
        logging.info(f"Пользователь {request.user} пытается изменить не свою статью {article}")

        raise NotAuthorPermissionsError

    update_data = data.dict(exclude_unset=True)  # Только переданные поля

    if 'category' in update_data:
        update_data['category'] = get_object_or_404(Category, id=update_data['category'])

    for attr, value in update_data.items():
        if hasattr(article, attr):
            setattr(article, attr, value)

    article.save()

    logging.info(f"Пользователь {request.user} обновляет статью {article}")

    return article


# D
@router.delete(get_url_path(ARTICLE_URL_PATH, "{article_id}"), auth=JWTAuth(), tags=ARTICLE_TAG)
def article_delete(request, article_id: int):
    article = get_object_or_404(Article, id=article_id)
    if article.author != request.user:
        logging.info(f"Пользователь {request.user} пытается удалить не свою статью {article}")
        raise NotAuthorPermissionsError
    article.delete()

    logging.info(f"Пользователь {request.user} удаляет статью {article}")

    return {"result": True, "details": "Статья удалена"}


# ====================================
# CRUD Комментариев


# C
@router.post(get_url_path(COMMENTARY_URL_PATH), response={201: CommentarySchema}, auth=JWTAuth(), tags=COMMENTARY_TAG)
def commentary_create(request, commentary: CommentarySchema):
    article = get_object_or_404(Article, id=commentary.article)
    author = request.user

    Commentary.objects.create(
        article=article,
        author=author,
        text=commentary.text,
    )

    return commentary


# R
@router.get(get_url_path(COMMENTARY_URL_PATH, "{commentary_id}"), response=CommentaryGetSchema, tags=COMMENTARY_TAG)
def commentary_retrieve(request, commentary_id: int):
    return get_object_or_404(Commentary, id=commentary_id)


@router.get(get_url_path(COMMENTARY_URL_PATH), response=list[CommentaryGetSchema], tags=COMMENTARY_TAG)
def commentaries_list(request):
    return Commentary.objects.select_related('article').all()


# U
@router.put(get_url_path(COMMENTARY_URL_PATH, "{commentary_id}"), response=CommentaryGetSchema, auth=JWTAuth(), tags=COMMENTARY_TAG)
def commentary_update(request, commentary_id: int, data: CommentaryUpdateSchema):
    commentary = get_object_or_404(Commentary, id=commentary_id)
    if commentary.author != request.user:
        raise NotAuthorPermissionsError

    update_data: dict = data.dict(exclude_unset=True)

    for attr, value in update_data.items():
        if hasattr(commentary, attr):
            setattr(commentary, attr, value)

    commentary.save()
    return commentary


# D
@router.delete(get_url_path(COMMENTARY_URL_PATH, '{commentary_id}'), auth=JWTAuth(), tags=COMMENTARY_TAG)
def commentary_delete(request, commentary_id):
    commentary = get_object_or_404(Commentary, id=commentary_id)
    if commentary.author != request.user:
        raise NotAuthorPermissionsError
    commentary.delete()

    return {"result": True, "details": "Комментарий удалён"}


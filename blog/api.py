from ninja import NinjaAPI
from .models import Article, Commentary, Category
from .schema import ArticleSchema, ArticleSchemaGet
from django.shortcuts import get_object_or_404


blog_api = NinjaAPI()


# C
@blog_api.post("/articles", response={201: ArticleSchema})
def article_create(request, article: ArticleSchema):
    article_category = get_object_or_404(Category, pk=article.category)
    Article.objects.create(
        title=article.title,
        text=article.text,
        category=article_category)
    return article


# R
@blog_api.get("/articles/{article_id}", response=ArticleSchemaGet)
def aticle_retrieve(request, article_id: int):
    return get_object_or_404(Article, id=article_id)


@blog_api.get('/articles', response=list[ArticleSchemaGet])
def articles_list(request):
    return Article.objects.select_related('category').all()

# U


# D

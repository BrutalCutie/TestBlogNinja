from ninja import NinjaAPI

from .models import User
from .schema import UserSchema

user_api = NinjaAPI()


@user_api.post("/register", response={201: UserSchema})
def create_user(request, article: UserSchema):
    user = User(
        username=article.username,
        first_name=article.first_name,
        last_name=article.last_name,
    )
    user.set_password(article.password)
    user.save()
    return user

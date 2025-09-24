from django.contrib.auth import authenticate
from ninja import Router
from ninja.errors import HttpError
from ninja_jwt.authentication import JWTAuth
from ninja_jwt.tokens import RefreshToken

from .models import User
from .schema import UserSchema, LoginSchema

router = Router()


@router.post("/register", response={201: UserSchema})
def create_user(request, article: UserSchema):
    user = User(
        username=article.username,
        first_name=article.first_name,
        last_name=article.last_name,
    )
    user.set_password(article.password)
    user.save()
    return user


@router.post('/login')
def login(request, credentials: LoginSchema):
    user = authenticate(username=credentials.username, password=credentials.password)
    if user is not None:
        refresh = RefreshToken.for_user(user)
        return {
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }
    raise HttpError(401, "Неверные учетные данные")


# Защищенный эндпоинт
@router.get('/hello', auth=JWTAuth())
def hello(request):
    return {"result": "Hello World"}

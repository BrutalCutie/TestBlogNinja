from django.contrib.auth import authenticate
from ninja import Router
from ninja.errors import HttpError
from ninja_jwt.authentication import JWTAuth
from ninja_jwt.tokens import RefreshToken

from config.custom_errors import NotUniqueUsername
from .models import User
from .schema import UserSchema, LoginSchema

router = Router()

AUTH_TAG = ["Auth"]


@router.post("/register", response={201: UserSchema}, tags=AUTH_TAG)
def create_user(request, user_data: UserSchema):
    if User.objects.filter(username=user_data.username).exists():
        raise NotUniqueUsername

    user_data = User(
        username=user_data.username,
        first_name=user_data.first_name,
        last_name=user_data.last_name,
    )
    user_data.set_password(user_data.password)
    user_data.save()
    return user_data


@router.post('/login', tags=AUTH_TAG)
def login(request, credentials: LoginSchema):
    user = authenticate(username=credentials.username, password=credentials.password)
    if user is not None:
        refresh = RefreshToken.for_user(user)
        return {
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }
    raise HttpError(401, "Неверные учетные данные")

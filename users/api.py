import logging

from django.contrib.auth import authenticate
from ninja import Router
from ninja.errors import HttpError
from ninja_jwt.authentication import JWTAuth
from ninja_jwt.tokens import RefreshToken

from config.custom_errors import NotUniqueUsername
from .models import User
from .schema import UserSchema, LoginSchema

router = Router()

logging.basicConfig(level=logging.INFO)

AUTH_TAG = ["Auth"]


@router.post("/register", response={201: UserSchema}, tags=AUTH_TAG)
def create_user(request, user_data: UserSchema):
    if User.objects.filter(username=user_data.username).exists():
        raise NotUniqueUsername

    user = User(
        username=user_data.username,
        first_name=user_data.first_name,
        last_name=user_data.last_name,
    )
    user.set_password(user_data.password)
    user.save()
    logging.info(f'Пользователь {user_data.username=} {user_data.id=} был создан')

    return user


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

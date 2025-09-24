# config/api.py
from ninja import NinjaAPI
from blog.api import router as blog_router
from users.api import router as users_router

api = NinjaAPI()

api.add_router("/blog/", blog_router)
api.add_router("/users/", users_router)

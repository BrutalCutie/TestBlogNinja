from ninja import Schema


class UserSchema(Schema):
    first_name: str
    last_name: str
    username: str
    password: str


class LoginSchema(Schema):
    username: str
    password: str

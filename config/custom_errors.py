from ninja.errors import HttpError


NotAuthorPermissionsError = HttpError(403, 'Вы не являетесь автором статьи')
NotUniqueUsername = HttpError(403, 'Данный username уже занят')

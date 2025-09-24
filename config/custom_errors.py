from ninja.errors import HttpError


NotAuthorPermissionsError = HttpError(403, 'Вы не являетесь автором')
NotUniqueUsername = HttpError(403, 'Данный username уже занят')

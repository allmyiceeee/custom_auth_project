from django.contrib.auth.models import AnonymousUser
from django.utils.functional import SimpleLazyObject
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, AuthenticationFailed


def get_user_from_token(request):
    print(f"Срабатывает {request.META.get('HTTP_AUTHORIZATION')}")
    # Пытаемся получить пользователя из токена
    auth = JWTAuthentication()
    try:
        auth_result = auth.authenticate(request)
        if auth_result:
            print(f"DEBUG: Пользователь найден: {auth_result[0]}")
            return auth_result[0]
    except (InvalidToken, AuthenticationFailed) as e:
        print(f"DEBUG: Ошибка аутентификации: {e}")
        pass
    return AnonymousUser()


class JWTAuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        request.user = SimpleLazyObject(lambda: get_user_from_token(request))
        response = self.get_response(request)
        return response


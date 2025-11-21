# Custom Auth API — Django + DRF + JWT + Role-Based Access Control

Полнофункциональный REST API с регистрацией, аутентификацией через JWT, мягким удалением профиля и централизованной системой авторизации по ролям и правилам доступа.

##  Возможности

-  Регистрация по email и пароль
-  JWT-аутентификация (access + refresh токены)
-  Собственная система ролей и правил доступа (RBAC)
-  Профиль пользователя: чтение, обновление, мягкое удаление
-  Защита приватных эндпоинтов через permission-классы
-  Логирование аутентификации в middleware
-  Поддержка blacklist refresh-токенов (опционально)

## Требования

- Python 3.12+
- Django 5.x
- Django REST Framework
- djangorestframework-simplejwt
- PostgreSQL 12+
- psycopg (драйвер PostgreSQL)

##  Быстрый старт

### Клонирование и подготовка

git clone https://github.com/yourusername/custom-auth-project.git
cd custom-auth-project
python -m venv .venv
source .venv/bin/activate # на Windows: .venv\Scripts\activate
pip install -r requirements.txt

### Настройка БД

В `myauth/settings.py` обновите DATABASES:

DATABASES = {
'default': {
'ENGINE': 'django.db.backends.postgresql',
'NAME': 'custom_auth_db',
'USER': 'auth_user',
'PASSWORD': 'ваш_пароль',
'HOST': 'localhost',
'PORT': '5432',
}
}

### Миграции и инициализация

python manage.py makemigrations
python manage.py migrate
python manage.py seed_data # заполнение ролей и прав
python manage.py runserver

##  Структура проекта

custom-auth-project/
├── myauth/
│ ├── settings.py
│ ├── urls.py
│ ├── wsgi.py
│ └── ...
├── authentication/
│ ├── models.py # CustomUser, Role, BusinessElement, AccessRoleRule
│ ├── serializers.py # UserRegisterSerializer, UserLoginSerializer, UserDetailSerializer
│ ├── views.py # RegisterView, LoginView, UserDetailView
│ ├── business_views.py # ProductListView, OrderListView
│ ├── permissions.py # HasResourcePermission
│ ├── middleware.py # JWTAuthMiddleware
│ ├── managers.py # CustomUserManager
│ ├── urls.py
│ ├── admin.py
│ └── management/
│ └── commands/
│ └── seed_data.py
├── requirements.txt
├── manage.py
└── README.md

### Аутентификация (AllowAny)

| Метод | Путь | Описание | Ответ |
|-------|------|---------|-------|
| POST | `/api/auth/register/` | Регистрация | 201: {user, refresh, access} |
| POST | `/api/auth/login/` | Вход | 200: {user, refresh, access} |
| POST | `/api/auth/logout/` | Выход | 200: {message} |

### Профиль (IsAuthenticated)

| Метод | Путь | Описание | Ответ |
|-------|------|---------|-------|
| GET | `/api/auth/profile/` | Получить профиль | 200: {user_data} |
| PATCH | `/api/auth/profile/` | Обновить профиль | 200: {updated_user} |
| DELETE | `/api/auth/profile/` | Удалить (мягко) | 204 No Content |

### Защищённые ресурсы (IsAuthenticated + HasResourcePermission)

| Метод | Путь | Описание | Ответ |
|-------|------|---------|-------|
| GET | `/api/auth/products/` | Список товаров | 200: {products} |
| POST | `/api/auth/products/` | Создать товар | 201: {product} |
| GET | `/api/auth/orders/` | Список заказов | 200: {orders} |

### Регистрация

curl -X POST http://127.0.0.1:8000/api/auth/register/
-H "Content-Type: application/json"
-d '{
"email": "user@example.com",
"first_name": "John",
"last_name": "Doe",
"patronymic": "",
"password": "StrongPass123",
"password_confirm": "StrongPass123"
}'

**Ответ (201):**
{
"user": {
"id": 1,
"email": "user@example.com",
"first_name": "John",
"last_name": "Doe",
"is_active": true,
"date_joined": "2025-11-21T12:00:00Z"
},
"refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
"access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}

### Получить продукты (с токеном)

curl -X GET http://127.0.0.1:8000/api/auth/products/
-H "Authorization: Bearer <ACCESS_TOKEN>"

**Ответ (200):**
{
"message": "Товары загружены для user@example.com",
"products": [
{"id": 1, "name": "Товар 1", "price": 100},
{"id": 2, "name": "Товар 2", "price": 200}
]
}

### Обновить профиль (PATCH)

curl -X PATCH http://127.0.0.1:8000/api/auth/profile/
-H "Authorization: Bearer <ACCESS_TOKEN>"
-H "Content-Type: application/json"
-d '{"first_name": "Jonathan"}'


**Ответ (200):**
{
"id": 1,
"email": "user@example.com",
"first_name": "Jonathan",
"last_name": "Doe",
"patronymic": "",
"is_active": true,
"date_joined": "2025-11-21T12:00:00Z"
}


### Удалить профиль (мягкое удаление)

curl -X DELETE http://127.0.0.1:8000/api/auth/profile/
-H "Authorization: Bearer <ACCESS_TOKEN>"

**Ответ (204 No Content)**

После удаления попытка входа вернёт:
{
"error": "Аккаунт деактивирован"
}

## Система прав доступа (RBAC)

Система контролируется тремя моделями:

### Role
Роль пользователя (Admin, User и т.д.)

### BusinessElement
Бизнес-ресурсы (Products, Orders и т.д.)

### AccessRoleRule
Матрица разрешений: для каждой пары (Role, BusinessElement) определяются флаги:
- `read_permission` — чтение одной записи
- `read_all_permission` — чтение всех записей
- `create_permission` — создание
- `update_permission` — обновление своей записи
- `update_all_permission` — обновление любой записи
- `delete_permission` — удаление своей записи
- `delete_all_permission` — удаление любой записи






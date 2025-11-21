from django.core.management.base import BaseCommand
from authentication.models import Role, BusinessElement, AccessRoleRule


class Command(BaseCommand):
    help = 'Заполнить базу тестовыми данными'

    def handle(self, *args, **options):
        #  роли
        admin_role, _ = Role.objects.get_or_create(
            name='Admin',
            defaults={'description': 'Администратор'}
        )
        manager_role, _ = Role.objects.get_or_create(
            name='Manager',
            defaults={'description': 'Менеджер'}
        )
        user_role, _ = Role.objects.get_or_create(
            name='User',
            defaults={'description': 'Обычный пользователь'}
        )
        
        #  бизнес-элементы
        products, _ = BusinessElement.objects.get_or_create(
            name='Products',
            defaults={'description': 'Товары'}
        )
        orders, _ = BusinessElement.objects.get_or_create(
            name='Orders',
            defaults={'description': 'Заказы'}
        )
        users, _ = BusinessElement.objects.get_or_create(
            name='Users',
            defaults={'description': 'Пользователи'}
        )
        
        #  правила доступа для Admin
        AccessRoleRule.objects.get_or_create(
            role=admin_role,
            business_element=products,
            defaults={
                'read_all_permission': True,
                'create_permission': True,
                'update_all_permission': True,
                'delete_all_permission': True,
            }
        )
        
        #  правила для Manager
        AccessRoleRule.objects.get_or_create(
            role=manager_role,
            business_element=products,
            defaults={
                'read_all_permission': True,
                'create_permission': True,
                'update_permission': True,
            }
        )
        
        #  правила для User
        AccessRoleRule.objects.get_or_create(
            role=user_role,
            business_element=products,
            defaults={
                'read_all_permission': True,
            }
        )
        
        self.stdout.write(self.style.SUCCESS('Тестовые данные созданы'))

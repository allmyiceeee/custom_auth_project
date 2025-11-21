from rest_framework.permissions import BasePermission
from .models import AccessRoleRule, BusinessElement


class HasResourcePermission(BasePermission):
    """
    Проверяет есть ли у пользователя право на действие с ресурсом
    """
    
    def __init__(self, action='read', resource_name=None):
        self.action = action
        self.resource_name = resource_name
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        if not request.user.role:
            return False 
        try:
            element = BusinessElement.objects.get(name=self.resource_name)
        except BusinessElement.DoesNotExist:
            return False
        try:
            rule = AccessRoleRule.objects.get(
                role=request.user.role,
                business_element=element
            )
        except AccessRoleRule.DoesNotExist:
            return False
        
        action_mapping = {
            'read': 'read_permission',
            'read_all': 'read_all_permission',
            'create': 'create_permission',
            'update': 'update_permission',
            'update_all': 'update_all_permission',
            'delete': 'delete_permission',
            'delete_all': 'delete_all_permission',
        }
        
        permission_field = action_mapping.get(self.action)
        if not permission_field:
            return False
        
        return getattr(rule, permission_field, False)

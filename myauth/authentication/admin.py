from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import ReadOnlyPasswordHashField

from .models import CustomUser, Role, AccessRoleRule, BusinessElement
# Register your models here.
admin.site.register(CustomUser)
admin.site.register(Role)
admin.site.register(AccessRoleRule)
admin.site.register(BusinessElement)

class UserCreationForm(forms.ModelForm):
    """Форма создания нового пользователя. Содержит все повторяющиеся поля и повтор пароля"""    
    
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Password confirmation', widget=forms.PasswordInput) 
    
    class Meta:
        model = CustomUser
        fields = ['email']

    def clean_password2(self):
        password1 = self.cleaned_data.get('password1')
        password2 = self.cleaned_data.get('password2')
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Пароли не совпадают")
        return password2
    
    def save(self, commit=True):
        """Сохранение пароля в хешируемом формате"""
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
        return user
    
    
class UserChangeForm(forms.ModelForm):
    """Форма для обновления данных пользователя"""
    
    
    password = ReadOnlyPasswordHashField()
    
    class Meta:
        model = CustomUser
        fields = ['email', 'password', 'is_active', 'is_staff']
    
class UserAdmin(BaseUserAdmin):
    #Форма для добавления и изменения данных пользователя
    
    form = UserChangeForm
    add_form = UserCreationForm
    
    list_display = ['email', 'is_staff']
    list_filter = ['is_staff']
    fieldsets = [
        (None, {'fields': ['email', 'password']}),
        ('Personal info', {'fields': ['email']}),
        ('Permissions', {'fields': ['is_staff']}),
    ]
    add_fieldsets = [
        (
            None, 
            {
                'classes': ['wide'],
                'fields': ['email', 'password1', 'password2']
            }
        )
    ]
    search_fields = ["email"]
    ordering = ["email"]
    filter_horizontal = []
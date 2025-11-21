from django.db import models
from django.contrib.auth.models import BaseUserManager, AbstractBaseUser, PermissionsMixin 

# Create your models here.

class CustomUserManager(BaseUserManager):
    def create_user(self,email, password=None, **extra_fields):
        if not email:
            raise ValueError('Почта не может быть пустой')
        
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('is_staff', True)
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Админ должен иметь права суперпользователя, is_superuser=True')
        
        return self.create_user(email, password, **extra_fields)
class Role(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
    
class CustomUser(AbstractBaseUser, PermissionsMixin ):
    email = models.EmailField(
        verbose_name="email address",
        max_length=255,
        unique=True
        )
    first_name = models.CharField(max_length=150, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    patronymic = models.CharField(max_length=150, blank=True)
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)   
    
    USERNAME_FIELD = 'email'
    required_fields = []
    
    objects = CustomUserManager()
    
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True, related_name='uesrs')
    
    def __str__(self):
        return self.email
    
    def has_perm(self, perm, obj = None):
        #Есть ли у пользователя разрешение?
        return True
    
    def has_module_perms(self, myauth):
        #Есть ли у пользователя разрешение на просмотр приложения X
        return True


class BusinessElement(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        
class AccessRoleRule(models.Model):
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='access_rules')
    business_element = models.ForeignKey(BusinessElement, on_delete=models.CASCADE)
    
    read_permission = models.BooleanField(default=False) 
    read_all_permission = models.BooleanField(default=False)
    create_permission = models.BooleanField(default=False)
    update_permission = models.BooleanField(default=False)
    update_all_permission = models.BooleanField(default=False)
    delete_permission = models.BooleanField(default=False)
    delete_all_permission = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('role', 'business_element')
        ordering = ['role', 'business_element']
        
    def __str__(self):
        return f'{self.role} -> {self.business_element}'
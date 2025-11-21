from rest_framework import serializers
from authentication.models import CustomUser


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length = 8)
    password_confirm = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['email', 'first_name', 'last_name', 'patronymic', 'password', 'password_confirm']

    def validate(self, data):
        if data['password'] != data['password_confirm']:
            raise serializers.ValidationError('Пароли не совпадают')
        
        if len(data['password']) < 8:
            raise serializers.ValidationError('Пароль должен содержать не менее 8 символов')

        return data
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = CustomUser(**validated_data)
        user.set_password(password)
        user.save()
        return user
class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)


class UserDetailSerializer(serializers.ModelSerializer):
    def update(self, instance, validated_data):
        for field in ('first_name', 'last_name', 'patronymic'):
            if field in validated_data:
                setattr(instance, field, validated_data[field])
        instance.save()
        return instance
    
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'first_name', 'last_name', 'patronymic', 'is_active', 'date_joined']
        read_only_fields = ['id', 'date_joined', 'is_active', 'date_joined']
    
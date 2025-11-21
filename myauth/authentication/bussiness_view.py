from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .permissions import HasResourcePermission
from rest_framework.permissions import IsAuthenticated


class ProductListView(APIView):
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        permission = HasResourcePermission(action='read', resource_name='Products')
        if not permission.has_permission(request, self):
            return Response(
                {'error': 'Доступ запрещен'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Mock данные
        products = [
            {'id': 1, 'name': 'Товар 1', 'price': 100},
            {'id': 2, 'name': 'Товар 2', 'price': 200},
        ]
        return Response({
            'message': f'Товары загружены для {request.user.email}', 
            'products': products
            } , status=status.HTTP_200_OK)
    
    def post(self, request):
        permission = HasResourcePermission(action='create', resource_name='Products')
        if not permission.has_permission(request, self):
            return Response(
                {'error': 'Доступ запрещен'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        return Response(
            {'message': 'Товар создан', 'data': request.data},
            status=status.HTTP_201_CREATED
        )
class OrderListView(APIView):
    """Макет API для заказов"""
    permission_classes = [IsAuthenticated]
    def get(self, request):
        print(f"DEBUG: request.user = {request.user}")
        print(f"DEBUG: is_authenticated = {request.user.is_authenticated}")
        orders = [
            {'id': 1, 'user': request.user.email, 'total': 300},
            {'id': 2, 'user': request.user.email, 'total': 150},
        ]
        return Response({
            'message': f'Заказы пользователя {request.user.email}',
            'orders': orders
        }, status=status.HTTP_200_OK)
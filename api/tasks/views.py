from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from .models import Task, Category
from .serializers import TaskSerializer, CategorySerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

    @action(detail=False, methods=['get'])
    def atrasadas(self, request):
        sete_dias_atras = timezone.now() - timedelta(days=7)
        tarefas_atrasadas = self.queryset.filter(is_done=False, created_at__lt=sete_dias_atras)
        serializer = self.get_serializer(tarefas_atrasadas, many=True)
        return Response(serializer.data)

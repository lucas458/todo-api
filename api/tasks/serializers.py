from rest_framework import serializers
from .models import Task, Category

class CategorySerializer(serializers.ModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='category-detail')

    class Meta:
        model = Category
        fields = ['id', 'url', 'name']

class TaskSerializer(serializers.ModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name='task-detail')
    category_name = serializers.CharField(source='category.name', read_only=True)

    class Meta:
        model = Task
        fields = [
            'id', 'url', 'title', 'description', 'priority', 'is_done', 
            'created_at', 'updated_at', 'category', 'category_name'
        ]

    def validate(self, data):
        # Prioridade Validation
        priority = data.get('priority')
        if not priority and self.instance:
            priority = self.instance.priority
            
        is_done = data.get('is_done', False)
        if 'is_done' not in data and self.instance:
            is_done = self.instance.is_done

        if priority == 'alta' and not is_done:
            alta_nao_concluidas = Task.objects.filter(priority='alta', is_done=False)
            
            if self.instance:
                alta_nao_concluidas = alta_nao_concluidas.exclude(pk=self.instance.pk)

            if alta_nao_concluidas.count() >= 3:
                raise serializers.ValidationError({"priority": "Já existem 3 tarefas com prioridade alta não concluídas."})
                
        return data

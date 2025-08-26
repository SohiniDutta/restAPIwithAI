from rest_framework import serializers
from myapp.models import studentList

class studentSerializer(serializers.ModelSerializer):
    class Meta():
        model  = studentList
        fields = '__all__'
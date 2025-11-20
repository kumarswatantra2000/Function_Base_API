from rest_framework import serializers
from .models import *
# Serializer for the Student model
class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student_db
        fields = '__all__'  # Include all fields from the Student model
        # Alternatively, you can specify fields explicitly:

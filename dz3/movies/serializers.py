from rest_framework import serializers
from .models import Movie
from datetime import date

class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'genre', 'description', 'year', 'created_at']
        read_only_fields = ['id', 'created_at']

    def validate_title(self, value):
        if len(value.strip()) < 2:
            raise serializers.ValidationError('Title must be at least 2 characters long.')
        return value

    def validate_year(self, value):
        current_year = date.today().year
        if value > current_year:
            raise serializers.ValidationError('Year cannot be in the future.')
        return value

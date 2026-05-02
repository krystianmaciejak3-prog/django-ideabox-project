from rest_framework import serializers
from .models import Idea


class IdeaSerializer(serializers.ModelSerializer):
    author_username = serializers.CharField(source='author.username', read_only=True)
    votes_count = serializers.IntegerField(source='votes.count', read_only=True)

    class Meta:
        model = Idea
        fields = [
            'id',
            'title',
            'description',
            'author',
            'author_username',
            'status',
            'votes_count',
            'created_at',
        ]
        read_only_fields = ['author', 'created_at']
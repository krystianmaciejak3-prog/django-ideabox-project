from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Idea, Vote
from .serializers import IdeaSerializer

class IdeaViewSet(viewsets.ModelViewSet):
    queryset = Idea.objects.all().order_by('-created_at')
    serializer_class = IdeaSerializer

    def get_queryset(self):
        queryset = Idea.objects.all().order_by('-created_at')

        voted = self.request.query_params.get('voted')
        if voted == '1' and self.request.user.is_authenticated:
            queryset = queryset.filter(votes__user=self.request.user)

        return queryset

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)

    @action(detail=True, methods=['post'])
    def vote(self, request, pk=None):
        idea = self.get_object()
        Vote.objects.get_or_create(idea=idea, user=request.user)
        return Response({'message': 'Oddano głos'}, status=status.HTTP_200_OK)

    @action(detail=True, methods=['post'])
    def unvote(self, request, pk=None):
        idea = self.get_object()
        Vote.objects.filter(idea=idea, user=request.user).delete()
        return Response({'message': 'Usunięto głos'}, status=status.HTTP_200_OK)
    from django.shortcuts import render

def frontend(request):
    return render(request, 'ideas/frontend.html')
from django.shortcuts import render

def frontend(request):
    return render(request, 'ideas/frontend.html')
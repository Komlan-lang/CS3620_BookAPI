from django.shortcuts import render
from rest_framework import viewsets
from .serializers import BookSerializer
from .models import BookData


# Create your views here.
class BookViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.all()
    serializer_class = BookSerializer


class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Favorites')    
    serializer_class = BookSerializer


class FantasyViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Fantasy')    
    serializer_class = BookSerializer    


class MysteryViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Mystery')    
    serializer_class = BookSerializer 


class ScienceFictionViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Science Fiction')    
    serializer_class = BookSerializer


class RomanceViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Romance')    
    serializer_class = BookSerializer


class BiographyViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Biography')    
    serializer_class = BookSerializer 



class HistoryViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='History')    
    serializer_class = BookSerializer


class SelfHelpViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Self-Help')    
    serializer_class = BookSerializer



class ChildrenViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact="Children's")
    serializer_class = BookSerializer



class HorrorViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Horror')    
    serializer_class = BookSerializer 


class ClassicViewSet(viewsets.ModelViewSet):
    queryset = BookData.objects.filter(category__iexact='Classic')    
    serializer_class = BookSerializer



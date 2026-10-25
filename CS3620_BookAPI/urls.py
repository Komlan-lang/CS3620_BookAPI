"""
URL configuration for CS3620_BookAPI project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from django.conf.urls.static import static
from django.conf import settings

from BookAPI.views import (
    BookViewSet,
    FantasyViewSet,
    MysteryViewSet,
    ScienceFictionViewSet,
    RomanceViewSet,
    BiographyViewSet,
    HistoryViewSet,
    SelfHelpViewSet,
    ChildrenViewSet,
    HorrorViewSet,
    ClassicViewSet,
)

router = routers.SimpleRouter()

router.register('BookAPI', BookViewSet, basename='book')
router.register('fantasy', FantasyViewSet, basename='fantasy')
router.register('mystery', MysteryViewSet, basename='mystery')
router.register('science-fiction', ScienceFictionViewSet, basename='science-fiction')
router.register('romance', RomanceViewSet, basename='romance')
router.register('biography', BiographyViewSet, basename='biography')
router.register('history', HistoryViewSet, basename='history')
router.register('self-help', SelfHelpViewSet, basename='self-help')
router.register('children', ChildrenViewSet, basename='children')
router.register('horror', HorrorViewSet, basename='horror')
router.register('classic', ClassicViewSet, basename='classic')

urlpatterns = [
    path('', include(router.urls)),
    path('admin/', admin.site.urls),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
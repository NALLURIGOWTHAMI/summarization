from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from summarizerapp import views

app_name = 'summarizerapp'

urlpatterns = [
    path('', views.loginpage, name='login'),
    path('register/', views.registerpage, name='register'),
    path('logout/', views.logoutpage, name='logout'),
    path('summarizer/', views.index, name='summarizer'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

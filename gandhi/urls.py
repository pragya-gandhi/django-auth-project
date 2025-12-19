"""
URL configuration for gandhi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from . import views
from .views import home



urlpatterns = [
        path('', home, name='home'),
    path('about-us',views.about_page),
    path('causes',views.causes_page),
    path('event',views.event_page),
    path('single',views.single_page),
    path('our-community',views.community_page),
    path('contact-us',views.contact_page),
    path('our-blog',views.blog_page),
    path('service',views.service_page),
    path('team',views.team_page),
    path('donate',views.donate_page),
    path('volunteer',views.volunteer_page),
    path("api/", views.coinbase_currencies),
    path('admin/', admin.site.urls),
    path('students/', include('students.urls')),
    path('charity/', include('charity.urls'))
]

if settings.DEBUG:
    urlpatterns+= static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
from . import views
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path

urlpatterns = [
    path('landing/', views.landing, name='landing'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('admin-page/', views.admin_page, name='admin_page'),
    path('user-page/', views.user_page, name='user_page'),
    path("about-us/", views.aboutUs, name="about-us"),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
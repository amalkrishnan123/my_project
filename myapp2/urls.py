from django.urls import path
from myapp2 import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('create/', views.create,name='create'),
    path('edit/<pk>',views.edit,name='edit'),
    path('delete/<pk>',views.delete,name='delete'),
    path('list/',views.list,name='list'),
    path('',views.signup,name='signup'),
    path('login/',views.login_fun,name='login'),
    path('logout/',views.logout_fun,name='logout'),

]

urlpatterns+=static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
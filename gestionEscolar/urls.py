from django.urls import path
from django.contrib.auth import views as auth_views
from gestionEscolar import views

urlpatterns = [
    path('', views.horario_list, name='horario_list'),
    path('new/', views.crear_horario, name='crear_horario'),
    path('editar/<int:pk>/', views.editar_horario, name='editar_horario'),
    path('delete/<int:pk>/', views.eliminar_horario, name='eliminar_horario'),
    path('generar_pdf/', views.generar_pdf_horarios, name='generar_pdf_horarios'),
    path(
        'login/',
        auth_views.LoginView.as_view(redirect_authenticated_user=True),
        name='login',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]

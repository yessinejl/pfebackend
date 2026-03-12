from django.urls import path
from . import views

urlpatterns = [
    # Liste et création
    path('equipements/', views.equipement_list, name='equipement_list'),
    path('equipements/create/', views.equipement_create, name='equipement_create'),
    # Détail
    path('equipements/<int:pk>/', views.equipement_detail_get, name='equipement_detail_get'),
    # Mise à jour
    path('equipements/<int:pk>/put/', views.equipement_update_put, name='equipement_update_put'),
    
    # Suppression
    path('equipements/<int:pk>/delete/', views.equipement_delete, name='equipement_delete'),
    # Mettre à jour le statut
]

from django.urls import path

from .views import (
    ClientCreateView,
    ClientDeleteView,
    ClientDetailView,
    ClientListView,
    ClientUpdateView,
    CompanyCreateView,
    CompanyDeleteView,
    CompanyListView,
    CompanyUpdateView,
    DashboardView,
    HomeRedirectView,
    InteractionCreateView,
    InteractionDeleteView,
    InteractionListView,
    InteractionUpdateView,
    RegisterView,
)

app_name = "crm"

urlpatterns = [
    path("", HomeRedirectView.as_view(), name="home"),
    path("registro/", RegisterView.as_view(), name="register"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
    path("empresas/", CompanyListView.as_view(), name="company-list"),
    path("empresas/nueva/", CompanyCreateView.as_view(), name="company-create"),
    path("empresas/<int:pk>/editar/", CompanyUpdateView.as_view(), name="company-update"),
    path("empresas/<int:pk>/eliminar/", CompanyDeleteView.as_view(), name="company-delete"),
    path("clientes/", ClientListView.as_view(), name="client-list"),
    path("clientes/nuevo/", ClientCreateView.as_view(), name="client-create"),
    path("clientes/<int:pk>/", ClientDetailView.as_view(), name="client-detail"),
    path("clientes/<int:pk>/editar/", ClientUpdateView.as_view(), name="client-update"),
    path("clientes/<int:pk>/eliminar/", ClientDeleteView.as_view(), name="client-delete"),
    path("interacciones/", InteractionListView.as_view(), name="interaction-list"),
    path("interacciones/nueva/", InteractionCreateView.as_view(), name="interaction-create"),
    path("interacciones/<int:pk>/editar/", InteractionUpdateView.as_view(), name="interaction-update"),
    path("interacciones/<int:pk>/eliminar/", InteractionDeleteView.as_view(), name="interaction-delete"),
]

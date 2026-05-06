from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Count, Q
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView, View

from .forms import ClientForm, CompanyForm, InteractionForm, RegistrationForm
from .models import Client, Company, Interaction


class HomeRedirectView(View):
    def get(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("crm:dashboard")
        return redirect("login")


class RegisterView(CreateView):
    form_class = RegistrationForm
    template_name = "registration/register.html"
    success_url = reverse_lazy("crm:dashboard")

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "crm/dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_clients"] = Client.objects.count()
        context["total_companies"] = Company.objects.count()
        context["total_interactions"] = Interaction.objects.count()
        context["active_clients"] = Client.objects.filter(status=Client.Status.ACTIVE).count()
        context["recent_clients"] = Client.objects.select_related("company").order_by("-created_at")[:5]
        context["top_companies"] = Company.objects.annotate(client_count=Count("clients")).order_by("-client_count", "name")[:5]
        return context


class CompanyListView(LoginRequiredMixin, ListView):
    model = Company
    template_name = "crm/company_list.html"
    context_object_name = "companies"


class CompanyCreateView(LoginRequiredMixin, CreateView):
    model = Company
    form_class = CompanyForm
    template_name = "crm/company_form.html"
    success_url = reverse_lazy("crm:company-list")


class CompanyUpdateView(LoginRequiredMixin, UpdateView):
    model = Company
    form_class = CompanyForm
    template_name = "crm/company_form.html"
    success_url = reverse_lazy("crm:company-list")


class CompanyDeleteView(LoginRequiredMixin, DeleteView):
    model = Company
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("crm:company-list")


class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = "crm/client_list.html"
    context_object_name = "clients"

    def get_queryset(self):
        queryset = Client.objects.select_related("company", "created_by").prefetch_related("sales_representatives")
        search_term = self.request.GET.get("q", "").strip()
        if search_term:
            queryset = queryset.filter(
                Q(first_name__icontains=search_term)
                | Q(last_name__icontains=search_term)
                | Q(email__icontains=search_term)
                | Q(company__name__icontains=search_term)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["q"] = self.request.GET.get("q", "").strip()
        return context


class ClientDetailView(LoginRequiredMixin, DetailView):
    model = Client
    template_name = "crm/client_detail.html"
    context_object_name = "client"

    def get_queryset(self):
        return Client.objects.select_related("company", "created_by").prefetch_related("sales_representatives", "interactions__account_manager")


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    template_name = "crm/client_form.html"

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientForm
    template_name = "crm/client_form.html"


class ClientDeleteView(LoginRequiredMixin, DeleteView):
    model = Client
    template_name = "crm/confirm_delete.html"
    success_url = reverse_lazy("crm:client-list")


class InteractionListView(LoginRequiredMixin, ListView):
    model = Interaction
    template_name = "crm/interaction_list.html"
    context_object_name = "interactions"

    def get_queryset(self):
        return Interaction.objects.select_related("client", "account_manager")


class InteractionCreateView(LoginRequiredMixin, CreateView):
    model = Interaction
    form_class = InteractionForm
    template_name = "crm/interaction_form.html"

    def get_initial(self):
        initial = super().get_initial()
        client_id = self.request.GET.get("client")
        if client_id:
            initial["client"] = client_id
        return initial

    def form_valid(self, form):
        if not form.instance.account_manager:
            form.instance.account_manager = self.request.user
        return super().form_valid(form)


class InteractionUpdateView(LoginRequiredMixin, UpdateView):
    model = Interaction
    form_class = InteractionForm
    template_name = "crm/interaction_form.html"


class InteractionDeleteView(LoginRequiredMixin, DeleteView):
    model = Interaction
    template_name = "crm/confirm_delete.html"

    def get_success_url(self):
        return reverse_lazy("crm:client-detail", args=[self.object.client_id])

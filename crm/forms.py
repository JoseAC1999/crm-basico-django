from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Client, Company, Interaction


class StyledFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            widget = field.widget
            existing_classes = widget.attrs.get("class", "")
            widget.attrs["class"] = f"{existing_classes} form-control".strip()
        for field_name in ("sales_representatives",):
            if field_name in self.fields:
                self.fields[field_name].widget.attrs["class"] = "form-select"


class RegistrationForm(StyledFormMixin, UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")


class CompanyForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Company
        fields = ("name", "industry", "website", "notes")
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 4}),
        }


class ClientForm(StyledFormMixin, forms.ModelForm):
    class Meta:
        model = Client
        fields = (
            "first_name",
            "last_name",
            "email",
            "phone",
            "position",
            "company",
            "status",
            "sales_representatives",
            "notes",
        )
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 4}),
            "sales_representatives": forms.SelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["company"].queryset = Company.objects.order_by("name")
        self.fields["sales_representatives"].queryset = User.objects.order_by("first_name", "username")


class InteractionForm(StyledFormMixin, forms.ModelForm):
    interaction_date = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(format="%Y-%m-%dT%H:%M", attrs={"type": "datetime-local"}),
    )
    follow_up_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = Interaction
        fields = (
            "client",
            "account_manager",
            "interaction_type",
            "subject",
            "notes",
            "interaction_date",
            "follow_up_date",
        )
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["client"].queryset = Client.objects.select_related("company").order_by("last_name", "first_name")
        self.fields["account_manager"].queryset = User.objects.order_by("first_name", "username")

from decimal import Decimal

from django import forms

from apps.accounts.forms import StyledFormMixin
from .models import Category


SORT_CHOICES = (
    ("new", "Сначала новые"),
    ("price_asc", "Цена по возрастанию"),
    ("price_desc", "Цена по убыванию"),
    ("name", "По названию"),
)


class CatalogFilterForm(StyledFormMixin, forms.Form):
    query = forms.CharField(label="Поиск", required=False)
    category = forms.ModelChoiceField(
        label="Категория",
        required=False,
        queryset=Category.objects.filter(is_active=True),
        empty_label="Все категории",
    )
    min_price = forms.DecimalField(label="Цена от", required=False, min_value=Decimal("0.00"), decimal_places=2)
    max_price = forms.DecimalField(label="Цена до", required=False, min_value=Decimal("0.00"), decimal_places=2)
    sort = forms.ChoiceField(label="Сортировка", choices=SORT_CHOICES, required=False)

    def clean(self):
        cleaned_data = super().clean()
        min_price = cleaned_data.get("min_price")
        max_price = cleaned_data.get("max_price")
        if min_price and max_price and min_price > max_price:
            raise forms.ValidationError("Минимальная цена не может быть больше максимальной.")
        return cleaned_data

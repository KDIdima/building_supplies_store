from django import forms

from apps.accounts.forms import StyledFormMixin


class CartAddProductForm(StyledFormMixin, forms.Form):
    quantity = forms.IntegerField(label="Количество", min_value=1, initial=1)
    override = forms.BooleanField(required=False, initial=False, widget=forms.HiddenInput)

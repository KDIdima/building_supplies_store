from django import forms

from apps.accounts.forms import StyledFormMixin


class OrderCreateForm(StyledFormMixin, forms.Form):
    customer_name = forms.CharField(label="Имя заказчика", max_length=255)
    phone = forms.CharField(label="Телефон", max_length=20)
    email = forms.EmailField(label="Email")
    delivery_address = forms.CharField(label="Адрес доставки", widget=forms.Textarea(attrs={"rows": 3}))
    comment = forms.CharField(label="Комментарий", widget=forms.Textarea(attrs={"rows": 3}), required=False)

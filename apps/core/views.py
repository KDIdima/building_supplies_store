from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.views.generic import TemplateView

from apps.catalog.models import Category, Product


class HomeView(TemplateView):
    template_name = "core/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["featured_categories"] = Category.objects.filter(is_active=True)[:4]
        context["new_products"] = Product.objects.filter(is_active=True).select_related("category")[:8]
        context["popular_products"] = (
            Product.objects.filter(is_active=True)
            .select_related("category")
            .order_by("-stock_quantity", "name")[:4]
        )
        return context


class AboutView(TemplateView):
    template_name = "core/about.html"


class ContactsView(TemplateView):
    template_name = "core/contacts.html"



def custom_404(request: HttpRequest, exception) -> HttpResponse:
    return render(request, "errors/404.html", status=404)



def custom_500(request: HttpRequest) -> HttpResponse:
    return render(request, "errors/500.html", status=500)

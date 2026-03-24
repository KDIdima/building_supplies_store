from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from apps.cart.forms import CartAddProductForm

from .forms import CatalogFilterForm
from .models import Category, Product


class ProductListView(ListView):
    model = Product
    template_name = "catalog/product_list.html"
    context_object_name = "products"
    paginate_by = 9

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True).select_related("category")
        self.filter_form = CatalogFilterForm(self.request.GET or None)
        if self.filter_form.is_valid():
            query = self.filter_form.cleaned_data.get("query")
            category = self.filter_form.cleaned_data.get("category")
            min_price = self.filter_form.cleaned_data.get("min_price")
            max_price = self.filter_form.cleaned_data.get("max_price")
            sort = self.filter_form.cleaned_data.get("sort")

            if query:
                queryset = queryset.filter(Q(name__icontains=query) | Q(short_description__icontains=query))
            if category:
                queryset = queryset.filter(category=category)
            if min_price is not None:
                queryset = queryset.filter(price__gte=min_price)
            if max_price is not None:
                queryset = queryset.filter(price__lte=max_price)

            ordering_map = {
                "price_asc": "price",
                "price_desc": "-price",
                "name": "name",
                "new": "-created_at",
            }
            queryset = queryset.order_by(ordering_map.get(sort or "new", "-created_at"))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["filter_form"] = self.filter_form
        context["current_category"] = None
        return context


class CategoryDetailView(ListView):
    model = Product
    template_name = "catalog/category_detail.html"
    context_object_name = "products"
    paginate_by = 9

    def dispatch(self, request, *args, **kwargs):
        self.category = get_object_or_404(Category, slug=kwargs["slug"], is_active=True)
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        queryset = Product.objects.filter(is_active=True, category=self.category).select_related("category")
        self.filter_form = CatalogFilterForm(self.request.GET or None)
        if self.filter_form.is_valid():
            query = self.filter_form.cleaned_data.get("query")
            min_price = self.filter_form.cleaned_data.get("min_price")
            max_price = self.filter_form.cleaned_data.get("max_price")
            sort = self.filter_form.cleaned_data.get("sort")

            if query:
                queryset = queryset.filter(Q(name__icontains=query) | Q(short_description__icontains=query))
            if min_price is not None:
                queryset = queryset.filter(price__gte=min_price)
            if max_price is not None:
                queryset = queryset.filter(price__lte=max_price)

            ordering_map = {
                "price_asc": "price",
                "price_desc": "-price",
                "name": "name",
                "new": "-created_at",
            }
            queryset = queryset.order_by(ordering_map.get(sort or "new", "-created_at"))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["current_category"] = self.category
        context["filter_form"] = self.filter_form
        return context


class ProductDetailView(DetailView):
    model = Product
    template_name = "catalog/product_detail.html"
    context_object_name = "product"
    slug_field = "slug"
    slug_url_kwarg = "slug"

    def get_queryset(self):
        return Product.objects.filter(is_active=True).select_related("category")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["cart_form"] = CartAddProductForm()
        context["related_products"] = (
            Product.objects.filter(category=self.object.category, is_active=True)
            .exclude(pk=self.object.pk)
            .select_related("category")[:4]
        )
        return context

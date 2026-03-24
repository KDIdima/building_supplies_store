from django.contrib import admin

from .models import Category, Product


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "created_at")
    list_filter = ("is_active",)
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "price", "stock_quantity", "brand", "is_active", "updated_at")
    list_filter = ("is_active", "category", "brand")
    search_fields = ("name", "sku", "brand", "short_description")
    list_select_related = ("category",)
    prepopulated_fields = {"slug": ("name",)}

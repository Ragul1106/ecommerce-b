from django.contrib import admin
from .models import Navbar
from django.utils.safestring import mark_safe
from django.contrib import admin
from .models import Brand, Color, Size, Product, ProductImage
from django.utils.html import format_html
from .models import AboutPage, AboutImage, AboutFeature
from .models import ContactPage, ContactSubmission
from .models import Banner, Overview, Category

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("id", "overlay_text")

@admin.register(Overview)
class OverviewAdmin(admin.ModelAdmin):
    list_display = ("id", "title")

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "title")

@admin.register(ContactPage)
class ContactPageAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'updated_at']
    readonly_fields = ['created_at', 'updated_at']

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'submitted_at']
    readonly_fields = ['submitted_at']
    list_filter = ['submitted_at']
    search_fields = ['name', 'email']

class AboutImageInline(admin.TabularInline):
    model = AboutImage
    extra = 1

class AboutFeatureInline(admin.TabularInline):
    model = AboutFeature
    extra = 3

@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    inlines = [AboutImageInline, AboutFeatureInline]

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")


@admin.register(Color)
class ColorAdmin(admin.ModelAdmin):
    list_display = ("name", "hex", "preview")
    def preview(self, obj):
        return format_html('<span style="display:inline-block;width:20px;height:20px;border-radius:50%;background:{};"></span>', obj.hex)
    preview.short_description = "Color"


@admin.register(Size)
class SizeAdmin(admin.ModelAdmin):
    list_display = ("label",)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    readonly_fields = ("preview",)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:60px"/>', obj.image.url)
        return ""

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("title", "brand", "category", "price", "is_active")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ProductImageInline]


@admin.register(Navbar)
class NavbarAdmin(admin.ModelAdmin):
    list_display = ("site_name", "logo_preview")
    readonly_fields = ("logo_preview",)

    def logo_preview(self, obj):
        if obj.logo:
            return mark_safe(f'<img src="{obj.logo.url}" style="height:60px;border-radius:50%;" />')
        return "No logo"
    logo_preview.short_description = "Logo Preview"
    


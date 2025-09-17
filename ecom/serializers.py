from rest_framework import serializers
from .models import Navbar
from rest_framework import serializers
from .models import Product, ProductImage, Brand, Color, Size, ProductImage
from .models import AboutPage, AboutImage, AboutFeature
from .models import ContactPage, ContactSubmission
from .models import Banner, Overview, Category

class BannerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Banner
        fields = ["id", "image", "overlay_text", "button_text"]

class OverviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Overview
        fields = ["id", "title", "description"]

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "title", "image"]

class ContactPageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactPage
        fields = '__all__'

class ContactSubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactSubmission
        fields = '__all__'

class AboutImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutImage
        fields = ["id", "image"]

class AboutFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutFeature
        fields = ["id", "title", "text"]

class AboutPageSerializer(serializers.ModelSerializer):
    images = AboutImageSerializer(many=True, read_only=True)
    features = AboutFeatureSerializer(many=True, read_only=True)

    class Meta:
        model = AboutPage
        fields = [
            "id",
            "section1_title",
            "section1_content",
            "section2_title",
            "section2_content",
            "images",
            "features",
            "overlay_image1",
            "overlay_image2",
        ]

class ProductImageSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()

    class Meta:
        model = ProductImage
        fields = ("id", "url", "alt_text", "order")

    def get_url(self, obj):
        request = self.context.get("request")
        if not obj.image:
            return None
        if request:
            return request.build_absolute_uri(obj.image.url)
        return obj.image.url


class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ("id", "name", "slug")


class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Color
        fields = ("id", "name", "hex")


class SizeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Size
        fields = ("id", "label")


class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    brand = BrandSerializer(read_only=True)
    colors = ColorSerializer(many=True, read_only=True)
    sizes = SizeSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = (
            "id",
            "title",
            "subtitle",
            "slug",
            "price",
            "mrp",
            "description",
            "category",
            "style",
            "brand",
            "sizes",
            "colors",
            "rating",
            "images",
        )


class NavbarSerializer(serializers.ModelSerializer):
    logo_url = serializers.SerializerMethodField()

    class Meta:
        model = Navbar
        fields = ("id", "site_name", "logo", "logo_url")

    def get_logo_url(self, obj):
        request = self.context.get("request")
        if not obj.logo:
            return None
        if request is None:
            # fallback: return relative url if request not present
            return obj.logo.url
        return request.build_absolute_uri(obj.logo.url)

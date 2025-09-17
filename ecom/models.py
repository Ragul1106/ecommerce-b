from django.db import models

class Banner(models.Model):
    image = models.ImageField(upload_to="banners/")
    overlay_text = models.CharField(max_length=200, blank=True, null=True)
    button_text = models.CharField(max_length=50, default="Shop Now")
    button_link = models.URLField(max_length=300, default="#")

    def __str__(self):
        return f"Banner {self.id}"

class Overview(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.title

class Category(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="categories/")

    def __str__(self):
        return self.title
    
class Brand(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)

    def __str__(self):
        return self.name


class Color(models.Model):
    name = models.CharField(max_length=50)
    hex = models.CharField(max_length=7, help_text="#rrggbb or named color")

    def __str__(self):
        return f"{self.name} ({self.hex})"


class Size(models.Model):
    # store labels like "Junior UK(3)", "UK(4)" or "US 8" etc.
    label = models.CharField(max_length=40)

    def __str__(self):
        return self.label


class Product(models.Model):
    CATEGORY_CHOICES = (
        ("womens", "Womens"),
        ("mens", "Mens"),
        ("kids", "Kids"),
    )

    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=255, blank=True)
    slug = models.SlugField(max_length=220, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    mrp = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default="womens")
    style = models.CharField(max_length=80, blank=True, help_text="e.g. Sandals, Trainers")
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True, related_name="products")
    sizes = models.ManyToManyField(Size, blank=True, related_name="products")
    colors = models.ManyToManyField(Color, blank=True, related_name="products")
    rating = models.FloatField(default=0.0)
    is_active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="products/")
    alt_text = models.CharField(max_length=200, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ("order",)

    def __str__(self):
        return f"{self.product.title} img#{self.order}"


class Navbar(models.Model):
    site_name = models.CharField(max_length=100, default="StepUp")
    logo = models.ImageField(upload_to="navbar_logos/", null=True, blank=True)

    class Meta:
        verbose_name = "Navbar"
        verbose_name_plural = "Navbar"

    def __str__(self):
        return self.site_name

from django.db import models

class AboutPage(models.Model):
    # Section 1
    section1_title = models.CharField(max_length=255)
    section1_content = models.TextField()

    # Section 2
    section2_title = models.CharField(max_length=255)
    section2_content = models.TextField()

    # Section 5 (two overlay images)
    overlay_image1 = models.ImageField(upload_to="about/")
    overlay_image2 = models.ImageField(upload_to="about/")

    def __str__(self):
        return "About Page Content"


class AboutImage(models.Model):
    """Section 3 - multiple images"""
    about_page = models.ForeignKey(AboutPage, related_name="images", on_delete=models.CASCADE)
    image = models.ImageField(upload_to="about/")

    def __str__(self):
        return f"Image {self.id} for AboutPage"


class AboutFeature(models.Model):
    """Section 4 - 3 features with title + text"""
    about_page = models.ForeignKey(AboutPage, related_name="features", on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    text = models.TextField()

    def __str__(self):
        return self.title

from django.db import models

class ContactPage(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='contact/')
    form_title = models.CharField(max_length=200, default="Enquiry Form")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class ContactSubmission(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Submission from {self.name}"
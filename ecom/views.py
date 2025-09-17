from rest_framework import viewsets, mixins, status
from django.core.mail import send_mail
from rest_framework.response import Response
from django.db.models import Q
from .models import Product, Brand, Color, Size, Navbar
from .serializers import ProductSerializer, NavbarSerializer
from rest_framework.pagination import LimitOffsetPagination
from .models import AboutPage
from .serializers import AboutPageSerializer
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from .models import ContactPage, ContactSubmission
from .serializers import ContactPageSerializer, ContactSubmissionSerializer
from .models import Banner, Overview, Category
from .serializers import BannerSerializer, OverviewSerializer, CategorySerializer

class BannerViewSet(viewsets.ModelViewSet):
    queryset = Banner.objects.all()
    serializer_class = BannerSerializer

class OverviewViewSet(viewsets.ModelViewSet):
    queryset = Overview.objects.all()
    serializer_class = OverviewSerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class ContactPageViewSet(viewsets.ModelViewSet):
    queryset = ContactPage.objects.all()
    serializer_class = ContactPageSerializer
    
    def get_queryset(self):
        # Return the latest contact page configuration
        return ContactPage.objects.order_by('-created_at')[:1]
    
    @action(detail=False, methods=['get'])
    def latest(self, request):
        # Get the latest contact page configuration
        contact_page = ContactPage.objects.order_by('-created_at').first()
        if not contact_page:
            # Return default data if no configuration exists
            default_data = {
                "title": "Contact Us",
                "description": "## For Online Orders\nImpatry: Complaint\n99/9/2020\n\nAny other queries\n99/9/2020\n99/9/2020\n10 AM-20 PM\n\nEmail: contentcreaters@n.inf@gmail.com",
                "form_title": "Enquiry Form"
            }
            return Response(default_data)
        
        serializer = ContactPageSerializer(contact_page)
        return Response(serializer.data)

class ContactSubmissionViewSet(viewsets.ModelViewSet):
    queryset = ContactSubmission.objects.all()
    serializer_class = ContactSubmissionSerializer
    
    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)

        # Extract data
        name = request.data.get("name")
        email = request.data.get("email")

        # Send confirmation email
        if email:
            send_mail(
                subject="Thank you for contacting us",
                message=f"Hi {name},\n\nThank you for reaching us. We will contact you shortly.\n\n- Team\n\nStepUp",
                from_email="yourcompany@gmail.com",
                recipient_list=[email],
                fail_silently=False,
            )

        return response

class AboutPageViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AboutPage.objects.all()
    serializer_class = AboutPageSerializer
    pagination_class = None

    def get_queryset(self):
        return AboutPage.objects.order_by("-id")[:1]

class ProductViewSet(mixins.ListModelMixin,mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    serializer_class = ProductSerializer
    pagination_class = LimitOffsetPagination

    def get_queryset(self):
        qs = Product.objects.filter(is_active=True).select_related("brand").prefetch_related(
            "images", "colors", "sizes"
        ).order_by("-created")

        # category filter
        category = self.request.query_params.get("category")
        if category:
            qs = qs.filter(category__iexact=category)

        # search
        q = self.request.query_params.get("search")
        if q:
            qs = qs.filter(
                Q(title__icontains=q) |
                Q(subtitle__icontains=q) |
                Q(description__icontains=q)
            )

        # style filter
        style = self.request.query_params.get("style")
        if style:
            qs = qs.filter(style__iexact=style)

        # brand filter
        brand = self.request.query_params.get("brands") or self.request.query_params.get("brand")
        if brand:
            if brand.isdigit():
                qs = qs.filter(brand__id=int(brand))
            else:
                qs = qs.filter(brand__slug=brand)

        # color filter
        color = self.request.query_params.get("color")
        if color:
            color = color.strip()
            if color.startswith("#"):
                qs = qs.filter(colors__hex__iexact=color)
            elif color.isdigit():
                qs = qs.filter(colors__id=int(color))
            else:
                qs = qs.filter(colors__name__iexact=color)

        # size filter
        size = self.request.query_params.get("size")
        if size:
            if size.isdigit():
                qs = qs.filter(sizes__id=int(size))
            else:
                qs = qs.filter(sizes__label__iexact=size)

        return qs.distinct()


class NavbarViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Navbar.objects.all().order_by("-id")
    serializer_class = NavbarSerializer

    def get_object(self):
        return self.queryset.first()


class FiltersViewSet(viewsets.ViewSet):
    """
    GET /core/filters/?category=womens
    """
    def list(self, request):
        category = request.query_params.get("category", "womens")
        base_qs = Product.objects.filter(is_active=True)
        if category:
            base_qs = base_qs.filter(category__iexact=category)

        # styles
        styles = list(base_qs.order_by().values_list("style", flat=True).distinct())
        styles = [s for s in styles if s]

        # sizes
        sizes = [{"id": s.id, "label": s.label} for s in Size.objects.filter(products__in=base_qs).distinct()]

        # brands
        brands = [{"id": b.id, "name": b.name, "slug": b.slug} for b in Brand.objects.filter(products__in=base_qs).distinct()]

        # colors
        colors = [{"id": c.id, "name": c.name, "hex": c.hex} for c in Color.objects.filter(products__in=base_qs).distinct()]

        return Response({
            "style": [{"id": s, "label": s, "value": s} for s in styles],
            "size": sizes,
            "brands": brands,
            "color": [{"id": c["id"], "name": c["name"], "value": c["hex"]} for c in colors],
        }, status=status.HTTP_200_OK)

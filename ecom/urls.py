from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet, NavbarViewSet, FiltersViewSet, AboutPageViewSet, ContactPageViewSet, ContactSubmissionViewSet, BannerViewSet, OverviewViewSet, CategoryViewSet

router = DefaultRouter()
router.register("banners", BannerViewSet, basename="banners")
router.register("overviews", OverviewViewSet, basename="overviews")
router.register("categories", CategoryViewSet, basename="categories")
router.register("products", ProductViewSet, basename="products")
router.register("navbar", NavbarViewSet, basename="navbar")
router.register("filters", FiltersViewSet, basename="filters")
router.register("about", AboutPageViewSet, basename='about')
router.register("contacts", ContactPageViewSet , basename='contacts')
router.register("submissions", ContactSubmissionViewSet , basename='submissions')


urlpatterns = [
    path("", include(router.urls)),
]

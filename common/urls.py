from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="home"),
]
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="home"),

    # ------- Sponsor APIlari
    path("sponsors", views.SponsorListAPIView.as_view(), name="sponsors"),
    path(
        "sponsors/<int:pk>", views.SponsorDetailAPIView.as_view(), name="sponsor-detail"
    ),
    path(
        "sponsors/create", views.SponsorCreateAPIView.as_view(), name="sponsor-create"
    ),
    path(
        "sponsors/update/<int:pk>",
        views.SponsorUpdateAPIView.as_view(),
        name="sponsor-update",
    ),
    path(
        "sponsors/delete/<int:pk>",
        views.SponsorDeleteAPIView.as_view(),
        name="sponsor-delete",
    ),
]
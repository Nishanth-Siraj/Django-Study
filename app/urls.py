from django.urls import path, include
from app.views import AuthorCreateApi

urlpatterns = [
    path("authors/create/", AuthorCreateApi.as_view(), name="author-create"),
]
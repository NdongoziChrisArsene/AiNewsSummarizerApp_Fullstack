from django.urls import path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema

from .views import ArticleListCreateView, summarize_view

# -------------------------
# Swagger Docs
# -------------------------
schema_view = get_schema_view(
    openapi.Info(
        title="🧠 AI News Summarizer API",
        default_version="v1",
        description="Fetch, summarize, and manage AI-generated news summaries.",
        contact=openapi.Contact(email="arsenendongozi@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

# -------------------------
# Swagger Decorator for Summarize Endpoint
# -------------------------
summarize_schema = swagger_auto_schema(
    method="post",
    operation_description="Summarize an article using Gemini AI (optionally translates it).",
    request_body=openapi.Schema(
        type=openapi.TYPE_OBJECT,
        properties={
            "content": openapi.Schema(type=openapi.TYPE_STRING, description="Full article text to summarize"),
            "target_language": openapi.Schema(type=openapi.TYPE_STRING, description="Target language (default: en)"),
            "article_id": openapi.Schema(type=openapi.TYPE_INTEGER, description="Optional: existing article ID to update"),
        },
        required=["content"]
    ),
    responses={
        200: openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                "summary": openapi.Schema(type=openapi.TYPE_STRING),
                "translated_summary": openapi.Schema(type=openapi.TYPE_STRING),
                "message": openapi.Schema(type=openapi.TYPE_STRING),
            },
        ),
        400: "Bad Request",
        404: "Article Not Found",
    }
)(summarize_view)

# -------------------------
# URL Patterns
# -------------------------
urlpatterns = [
    path("articles/", ArticleListCreateView.as_view(), name="article-list-create"),
    path("summarize/", summarize_schema, name="summarize-article"),

    # Swagger UI / Redoc
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="schema-swagger-ui"),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
    path("swagger.json", schema_view.without_ui(cache_timeout=0), name="schema-json"),
]

from rest_framework import generics, permissions, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .models import Article
from .serializers import ArticleSerializer
from .gemini_utils import summarize_article


# -------------------------
# ✅ GET & POST Only (List + Create)
# -------------------------
class ArticleListCreateView(generics.ListCreateAPIView):
    """
    GET: List all articles
    POST: Create a new article
    """
    queryset = Article.objects.all().order_by('-published_at')
    serializer_class = ArticleSerializer
    permission_classes = [permissions.AllowAny]


# -------------------------
# ✅ Summarization Endpoint (POST only)
# -------------------------
@api_view(["POST"])
@permission_classes([permissions.AllowAny])
def summarize_view(request):
    """
    Summarize a given article text using Gemini AI.
    Optional: translate it to another language and/or
    update an existing Article if 'article_id' is given.
    """
    content = request.data.get("content", "")
    language = request.data.get("target_language", "en")
    article_id = request.data.get("article_id", None)

    if not content.strip():
        return Response({"error": "Missing 'content' field."}, status=status.HTTP_400_BAD_REQUEST)

    # Call Gemini summarizer
    result = summarize_article(content, language)
    summary = result.get("summary")
    translated = result.get("translated_summary")

    # Optional: Save summaries to an article
    if article_id:
        try:
            article = Article.objects.get(id=article_id)
            article.summary = summary
            article.translated_summary = translated
            article.save()
        except Article.DoesNotExist:
            return Response({"error": "Article not found."}, status=status.HTTP_404_NOT_FOUND)

    return Response({
        "summary": summary,
        "translated_summary": translated,
        "message": "✅ Summarization complete."
    }, status=status.HTTP_200_OK)

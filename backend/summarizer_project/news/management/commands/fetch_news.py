from django.core.management.base import BaseCommand
from news.fetch_news import fetch_and_summarize

class Command(BaseCommand):
    help = 'Fetch latest news and summarize with Gemini'

    def handle(self, *args, **kwargs):
        fetch_and_summarize()
        self.stdout.write(self.style.SUCCESS('Successfully fetched and summarized news.'))

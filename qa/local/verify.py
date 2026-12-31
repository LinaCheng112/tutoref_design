"""Check durable state after the duplicate request before retrying delivery."""
from django.conf import settings
from features.review.models import Announcement, ResultPublication, FeedbackItem, EmailLog

assert settings.SETTINGS_MODULE == 'qa_local' and settings.EMAIL_PORT == 21025
assert settings.DATABASES['default']['PORT'] == '25439'
result = Announcement.objects.get(title='QA result')
pub = ResultPublication.objects.get(announcement=result)
assert ResultPublication.objects.filter(review_job=pub.review_job).count() == 1
assert FeedbackItem.objects.filter(review_job=pub.review_job,body='QA 初驗回饋').count() == 1
logs = EmailLog.objects.filter(announcement=result)
failed = list(logs.filter(status='failed').values_list('recipient__name',flat=True))
assert failed == ['writer'] and logs.get(status='failed').error == 'QA simulated bounce'
assert logs.filter(status='sent',recipient__name='parent').exists()

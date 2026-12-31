import os
from config.settings_test import *
import sys

def local_connections(event, args):
    if event == 'socket.connect' and isinstance(args[1], tuple) and args[1][0] not in ('127.0.0.1', '::1'):
        raise PermissionError('Local QA only')

sys.addaudithook(local_connections)
FRONTEND_URL = 'http://127.0.0.1:23000'
CORS_ALLOWED_ORIGINS = CSRF_TRUSTED_ORIGINS = [FRONTEND_URL]
EMAIL_BACKEND = REVIEW_NOTIFICATION_EMAIL_BACKEND = MEMBER_INVITATION_EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST, EMAIL_PORT = '127.0.0.1', 21025
EMAIL_HOST_USER = EMAIL_HOST_PASSWORD = ''
EMAIL_USE_TLS = EMAIL_USE_SSL = False
DEFAULT_FROM_EMAIL = 'no-reply@example.test'
CELERY_TASK_ALWAYS_EAGER = True
CELERY_BROKER_URL = 'memory://'
CELERY_RESULT_BACKEND = 'cache+memory://'

# Simulate a single bounced result message. Real SMTP deliveries stay on Mailpit.
from django.core.mail.backends.smtp import EmailBackend

class OneBounce(EmailBackend):
    bounced = False

    def send_messages(self, messages):
        if not OneBounce.bounced and any(
            m.subject.endswith('QA result') and m.to == ['writer@example.test'] for m in messages
        ):
            OneBounce.bounced = True
            raise OSError('QA simulated bounce')
        return super().send_messages(messages)

if os.environ.get('QA_INJECT_FAILURE') == '1':
    REVIEW_NOTIFICATION_EMAIL_BACKEND = 'qa_local.OneBounce'

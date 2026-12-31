#!/bin/bash
set -euo pipefail
umask 077
cd "$(dirname "$0")"
work=$(mktemp -d /tmp/tutoref-qa.XXXXXXXX)
password=$(openssl rand -hex 18)
container=$(docker run -d -p 127.0.0.1::5432 -e POSTGRES_PASSWORD="$password" postgres:17.5)
echo "Retained container ID: $container"
trap 'docker stop "$container" >/dev/null' EXIT
port=$(docker port "$container" 5432/tcp | cut -d: -f2)
for i in {1..50}; do
  if docker exec "$container" pg_isready -h 127.0.0.1 -U postgres >/dev/null; then break; fi
  sleep .5
done
cat > "$work/qa_settings.py" <<'PY'
from config.settings_test import *
import os,sys
def isolate(event,args):
    if event=='socket.connect' and isinstance(args[1],tuple) and args[1][0] not in ('127.0.0.1','::1'):
        raise PermissionError('Local tests only')
sys.addaudithook(isolate)
MEMBER_INVITATION_EMAIL_BACKEND = REVIEW_NOTIFICATION_EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'
SECRET_KEY = "isolated-qa-only"
ALLOWED_HOSTS = ["testserver","localhost"]
DATABASES = {"default":dict(ENGINE="django.db.backends.postgresql",HOST="127.0.0.1",
    PORT=os.environ["QA_TMP_PORT"],NAME="postgres",USER="postgres",PASSWORD=os.environ["QA_TMP_PASSWORD"])}
EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"
CELERY_BROKER_URL = "memory://"
CELERY_RESULT_BACKEND = "cache+memory://"
PY
echo "$work"
qa=$PWD
python=$qa/../../tutoref_backend/.venv/bin/python
cd "${QA_SRC:-$qa/../..}/tutoref_backend"
git rev-parse --short HEAD
for item in common config features utils manage.py tests pyproject.toml; do cp -R "$item" "$work/"; done
cd "$work"
if [[ "$*" == *test_acceptance.py* ]]; then cp "$qa/local/test_acceptance.py" tests/review/; fi
export QA_TMP_PORT="$port" QA_TMP_PASSWORD="$password" PYTHONPATH="$work:$PWD" PYTHONDONTWRITEBYTECODE=1
export SECRET_KEY=local-only DATABASE_HOST=127.0.0.1 DATABASE_PORT="$port" DATABASE_USER=postgres DATABASE_DB=postgres DATABASE_PASSWORD="$password"
if [[ "$#" == 0 ]]; then set -- tests/review tests/organization; fi
"$python" -m pytest --reuse-db -o addopts='' --ds=qa_settings -p no:cacheprovider -q --tb=short --junitxml="$work/results.xml" "$@" | tee "$work/pytest.log" | tail -16

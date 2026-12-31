#!/bin/bash
set -euo pipefail
umask 077
cd "$(dirname "$0")"
qa=$PWD
base=$(cd ../../.. && pwd)
export QA_SRC=${QA_SRC:-$base}
back=$QA_SRC/tutoref_backend
front=$QA_SRC/tutoref
work=$(mktemp -d /tmp/tutoref-e2e.XXXXXXXX)
echo "$work"
export QA_WORK="$work"
export QA_PY="$base/tutoref_backend/.venv/bin/python"
cleanup() {
  for pid in "${web:-}" "${api:-}"; do if [ -n "$pid" ]; then kill "$pid" 2>/dev/null || true; fi; done
  for id in "${mail:-}" "${db:-}"; do if [ -n "$id" ]; then docker stop "$id" >/dev/null || true; fi; done
}
trap cleanup EXIT
trap 'exit 130' INT TERM
export DATABASE_PASSWORD=$(openssl rand -hex 20) SECRET_KEY=$(openssl rand -hex 32)
export DATABASE_USER=postgres DATABASE_DB=postgres DATABASE_HOST=127.0.0.1 DATABASE_PORT=25439
db=$(docker run -d -p 127.0.0.1:25439:5432 -e POSTGRES_PASSWORD="$DATABASE_PASSWORD" postgres:17.5)
mail=$(docker run -d -e MP_DATABASE=/tmp/qa-mailpit.db -p 127.0.0.1:21025:1025 -p 127.0.0.1:28025:8025 axllent/mailpit:v1.22.3)
echo "Retained container IDs: $db $mail"
mkdir "$work/api" "$work/web"
for item in common config features utils manage.py; do cp -R "$back/$item" "$work/api/"; done
for item in src public tsconfig.json package.json postcss.config.mjs next.config.ts tailwind.config.ts; do cp -R "$front/$item" "$work/web/"; done
ln -s "$base/tutoref/node_modules" "$work/web/node_modules"
export PYTHONDONTWRITEBYTECODE=1 DJANGO_SETTINGS_MODULE=qa_local
cp qa_local.py "$work/api/"
cd "$work/api"
py=$base/tutoref_backend/.venv/bin/python
for i in {1..50}; do
  if docker exec "$db" pg_isready -h 127.0.0.1 -U postgres >/dev/null; then break; fi
  sleep .5
done
"$py" manage.py migrate --noinput > "$work/migrate.log" 2>&1 || { tail -15 "$work/migrate.log"; exit 1; }
"$py" manage.py shell < "$qa/seed.py" > "$work/seed.log" 2>&1 || { tail -15 "$work/seed.log"; exit 1; }
QA_INJECT_FAILURE=1 "$py" manage.py runserver 127.0.0.1:28000 --noreload > "$work/api.log" 2>&1 &
api=$!
cd "$work/web"
export NEXT_TELEMETRY_DISABLED=1 NEXT_PUBLIC_API_BASE_URL=http://127.0.0.1:28000/api/v2
node node_modules/next/dist/bin/next dev -H 127.0.0.1 -p 23000 > "$work/web.log" 2>&1 &
web=$!
for i in {1..60}; do
  kill -0 "$api" "$web"
  if curl -fsS http://127.0.0.1:28000/api/v2/auth/csrf/ >/dev/null 2>&1 && curl -fsS http://127.0.0.1:23000/login >/dev/null 2>&1; then
    echo "Ready: web 23000, API 28000, Mailpit 28025"
    cd "$qa"
    if [[ ${1:-} == --serve ]]; then wait "$api"; else node flow.mjs; fi
    exit
  fi
  sleep 1
done
tail "$work/api.log" "$work/web.log"; exit 1

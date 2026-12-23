# ЛР 2. Docker Compose

## Запуск из корня репозитория

```bash
cd lab2
docker compose up -d --build
docker compose ps -a
```

После запуска у `db` статус `Up (healthy)`, у `init` - `Exited (0)`, у `app` - `Up`.

## Описание `docker-compose.yml`

Все три сервиса используют сеть `voting` и читают настройки подключения к базе из `.env`. Для `init` и `app` Compose собирает один образ `itmo-vote:lab2` из Dockerfile.

- `db` хранит данные PostgreSQL в томе `votes`. Готовность базы проверяет `pg_isready`.
- `init` ждёт готовности базы, создаёт таблицу `votes`, если её ещё нет, и завершается.
- `app` запускает голосование после успешного завершения `init`. Compose пробрасывает порт 5000 контейнера на локальный порт 8082.

## Ответы на вопросы

**Как ограничить CPU и память?** Указать лимиты в настройках сервиса в `docker-compose.yml`, например `cpus: 0.5` и `mem_limit: 256m`.

**Как запустить только один сервис?** `docker compose up -d --no-deps db` запустит только PostgreSQL. Флаг `--no-deps` отключает запуск зависимостей.

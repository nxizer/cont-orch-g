# ЛР 3. Kubernetes

## Ход работы

Подняли локальный кластер командой `kind create cluster --name itmo`. Для PostgreSQL и Nextcloud создали отдельные ConfigMap и Secret. Логин и пароль базы, а также пароль администратора Nextcloud хранятся в Secret. Остальные параметры берём из ConfigMap.

```bash
cd lab3
kubectl create namespace lab3
kubectl -n lab3 apply -f postgres.yml
kubectl -n lab3 rollout status deployment/postgres
kubectl -n lab3 apply -f nextcloud.yml
kubectl -n lab3 rollout status deployment/nextcloud
kubectl -n lab3 get pods,svc
kubectl -n lab3 port-forward svc/nextcloud 18083:80
```

У Nextcloud проба liveness проверяет порт 80, а readiness запрашивает страницу входа `/login`.

![Подключённые сервисы, настройки и пробы Nextcloud](screenshots/cluster.png)

Вошли в Nextcloud под учётной записью `labadmin` и открыли список файлов.

![Файлы Nextcloud](screenshots/nextcloud.png)

## Ответы на вопросы

**Важен ли порядок применения манифестов?**

Kubernetes примет Deployment до создания ConfigMap и Secret, но контейнер без них не запустится. Service можно создать до или после Deployment. Мы сначала дождались готовности PostgreSQL, потому что при первой установке Nextcloud создаёт таблицы в базе.

**Что произойдёт, если уменьшить число реплик PostgreSQL до нуля, а затем вернуть одну?**

При масштабировании до нуля Kubernetes удалил под вместе с данными, поскольку у PostgreSQL нет постоянного тома. Новый под запустился с пустой базой. Вместо 139 таблиц осталось 0, страница входа вернула HTTP 500. Под Nextcloud продолжил работать, но перестал проходить проверку readiness.

![Число таблиц и ответ страницы входа до и после масштабирования](screenshots/scale.png)

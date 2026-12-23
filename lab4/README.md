# ЛР 4. More Kubernetes

## Ход работы

Развернули голосование из ЛР 2 в кластере `itmo` из ЛР 3. Для PostgreSQL и приложения создали отдельные Deployment и Service. Адрес и имя базы указали в ConfigMap, логин и пароль вынесли в Secret.

Команды выполнили из корня репозитория.

```bash
docker build --provenance=false -t itmo-vote:lab4 ./lab2
kind load docker-image itmo-vote:lab4 --name itmo
kubectl create namespace lab4
kubectl -n lab4 apply -f lab4/postgres.yml
kubectl -n lab4 rollout status deployment/postgres --timeout=150s
kubectl -n lab4 apply -f lab4/vote.yml
kubectl -n lab4 rollout status deployment/vote --timeout=120s
kubectl -n lab4 get pods,svc,pvc
kubectl -n lab4 port-forward svc/vote 18084:5000
```

Init-контейнер запускает `flask init-db` и создаёт таблицу `votes`, если её ещё нет. Затем стартует приложение из того же образа. Liveness проверяет порт 5000, readiness запрашивает страницу `/`, которая читает голоса из базы.

![Сервисы, метки, завершение init-контейнера и пробы](screenshots/cluster.png)

## Проверка постоянного тома

После 11 голосов удалили под PostgreSQL. Новый под подключил тот же том через PVC `votes-data`. Все 11 голосов сохранились.

![Под и том PostgreSQL до и после удаления пода](screenshots/volume.png)

![Результаты первого вопроса после перезапуска базы](screenshots/vote.png)

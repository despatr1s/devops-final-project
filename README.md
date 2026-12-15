# DevOps Final Project (Практична №15)

Мінімальний Flask-сервіс, контейнеризований у Docker, з CI на GitHub Actions та структурованими логами.

## Запуск
```bash
docker build -t devops-final .
docker run -p 8080:5000 devops-final
```
Після запуску: `http://localhost:8080/` (200), `/health` (200), `/error` (500 + ERROR у логах).
Порт 8080 на хості обрано, бо на macOS порт 5000 займає AirPlay Receiver.

## Тести
```bash
pip install -r requirements.txt
pytest
```

## CI
GitHub Actions (`.github/workflows/ci.yml`) при кожному push: збирає образ, запускає контейнер, виконує smoke-тест через `curl -f` (CI падає, якщо сервіс не відповідає 200), виводить логи контейнера та сканує образ Trivy.

## Моніторинг
Застосунок пише структуровані JSON-логи в stdout з рівнями INFO та ERROR; їх видно через `docker logs`.

## AI Usage
Використовував Claude як помічника під час виконання роботи: для пояснення завдання, планування структури проєкту та налагодження помилок. Усі файли я створив, запустив і перевірив локально самостійно.
## Розмір образу (multi-stage vs single-stage)
| Образ | Розмір на диску | Вміст |
|---|---|---|
| devops-single (python:3.12, один етап, Dockerfile.single) | 1.65 GB | 413 MB |
| devops-final (python:3.12-slim, multi-stage, Dockerfile) | 270 MB | 58 MB |

Основне зменшення дає slim-база; multi-stage відокремлює етап збірки від фінального образу.

## Безпека
У CI окремим кроком Trivy сканує образ на CRITICAL/HIGH вразливості (з виправленнями); пайплайн падає, якщо знайдено. Системні пакети оновлюються в Dockerfile (`apt-get upgrade`).

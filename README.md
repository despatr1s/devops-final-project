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
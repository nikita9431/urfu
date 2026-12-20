\# FastAPI Microservices Project



Два микросервиса на FastAPI с хранением данных в SQLite в Docker-томах.



\## Сервисы

\- \*\*todo-service\*\* (порт 8000): CRUD-операции для списка задач.

\- \*\*url-shortener\*\* (порт 8001): создание коротких ссылок, редирект и информация о ссылке.



\## Запуск через Docker


docker compose up --build -d



Документация Swagger:



http://localhost:8000/docs



http://localhost:8001/docs

Остановка:



docker compose down


ToDo-сервис

cd todo-service

pip install -r requirements.txt

uvicorn main:app --host 0.0.0.0 --port 8000

Сервис коротких ссылок

cd url-shortener

pip install -r requirements.txt

uvicorn main:app --host 0.0.0.0 --port 8001

Основные эндпоинты

ToDo: POST /tasks, GET /tasks, GET /tasks/{id}, PUT /tasks/{id}, DELETE /tasks/{id}



Short URL: POST /shorten, GET /info/{short\_code}, GET /{short\_code} (редирект 307)






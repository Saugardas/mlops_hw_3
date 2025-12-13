## ДЗ №3 Петров Василий

### Описание

В качестве модели будет использоваться классификатор ирисов Фишера из ДЗ-1:
Модель на вход получает sepal_length: float, sepal_width: float и отдает метку класса

- models/model.pkl - сама модель
- models/scaler.pkl - для преобразования данных
- models/class_names.pkl - для получения имен классов

### Сборка и запуск

(Опционально) создать новое окружение (например через conda):

`conda create -n mlops_hw_3 python=3.12`
`conda activate mlops_hw_3`

Установить зависимости:
`pip install -r requirements.txt`


## API

Сервис предоставляет следующие эндпоинты:

### `GET /health`
Проверка работоспособности сервиса.

Ответ:
```json
{"status": "ok", "version": "v1.0.0"}
```

### `GET /predict`

Параметры:
* sepal_length — длина чашелистика (число)
* sepal_width — ширина чашелистика (число)

Пример запроса: `/predict?sepal_length=5.1&sepal_width=3.4`

Ответ:
```json
{"prediction": "Setosa"}
```

## Установка:

Ставим библиотеки:

`pip install -r requirements.txt`

Запускаем сервер:

`uvicorn app.main:app --reload`

Запуск через Docker:

`docker build -t ml-service:v1 .`

`docker run -p 8000:8000 ml-service:v1`

Проверка:

![alt text](image.png)

![alt text](image-1.png)

## Стратегия развертывания

Выбрана Canary с распределением трафика

Две версии модели:

docker build -t ml-service:v1.0.0 --build-arg MODEL_VERSION=v1.0.0 .
docker build -t ml-service:v1.1.0 --build-arg MODEL_VERSION=v1.1.0 .

Запустим через `docker compose up`
Веса определены в nginx.conf (9:1)

Проверим логи:

![alt text](image-2.png)

Видно, что в основном вызывалась версия v1, но также есть и один вызов v2

После выкатки образ доступен в github-registry (см packages):

![alt text](image-3.png)

В процессе проверяется /health

![alt text](image-4.png)
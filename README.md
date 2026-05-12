# Домашнее задание: RabbitMQ HA Cluster
**Студент:** Станислав Лукин

---

## Задание 1. Установка RabbitMQ

### Выполненные действия:
1. Создана директория проекта ~/rabbitmq-hw
2. Создан docker-compose.single.yml для запуска одного узла RabbitMQ
3. Запущен контейнер с RabbitMQ 3.10.7-management

### Использованные команды:
```bash
docker compose -f docker-compose.single.yml up -d
docker compose -f docker-compose.single.yml ps
```

### Результат:
Веб-интерфейс RabbitMQ доступен по адресу: http://192.168.100.200:15672
Логин: test, Пароль: test

![Веб-интерфейс RabbitMQ](screenshots/task1_web_interface.png)

---

## Задание 2. Отправка и получение сообщений

### Выполненные действия:
1. Установлена библиотека pika в виртуальное окружение Python
2. Создан producer.py для отправки сообщений в очередь "hello"
3. Создан consumer.py для получения сообщений из очереди "hello"

### Использованные команды:
```bash
python3 -m venv venv
source venv/bin/activate
pip install pika
python3 producer.py
python3 consumer.py
```

### Скриншот очереди "hello" в веб-интерфейсе:
![Очередь hello](screenshots/task2_queue_hello.png)

### Результат выполнения consumer.py:
![Consumer output](screenshots/task2_consumer_output.png)

---

## Задание 3. Подготовка HA кластера

### Выполненные действия:
1. Создан docker-compose.cluster.yml для двух узлов RabbitMQ
2. Узлы объединены в кластер
3. Создана политика ha-all для всех очередей
4. Протестирована отказоустойчивость кластера

### Использованные команды:

#### Запуск кластера:
```bash
docker compose -f docker-compose.cluster.yml up -d
```

#### Объединение узлов в кластер:
```bash
docker exec rmq02 rabbitmqctl stop_app
docker exec rmq02 rabbitmqctl reset
docker exec rmq02 rabbitmqctl join_cluster rabbit@rmq01
docker exec rmq02 rabbitmqctl start_app
```

#### Создание политики ha-all:
```bash
docker exec rmq01 rabbitmqctl set_policy ha-all ".*" ha-mode:all
```

### Результаты:

#### Вывод cluster_status на rmq01:
![Cluster status rmq01](screenshots/task3_cluster_status_rmq01.png)

#### Вывод cluster_status на rmq02:
![Cluster status rmq02](screenshots/task3_cluster_status_rmq02.png)

#### Ноды в кластере (веб-интерфейс):
![Cluster nodes](screenshots/task3_cluster_nodes.png)

#### Политика ha-all:
![HA policy](screenshots/task3_policy_ha-all.png)

#### Проверка очереди на обоих узлах:
![Queue check on both nodes](screenshots/task3_queue_check.png)

### Тест отказоустойчивости:

#### Отключение первой ноды:
```bash
docker stop rmq01
```

#### Запуск consumer на второй ноде:
```bash
python3 consumer_cluster.py
```

#### Результат (сообщение получено от второй ноды):
![Consumer after failover](screenshots/task3_consumer_failover.png)

---

## Вывод

HA кластер RabbitMQ успешно развернут. При отключении одной из нод, consumer продолжает получать сообщения от другой ноды, что подтверждает отказоустойчивость кластера.

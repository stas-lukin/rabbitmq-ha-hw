import pika

# Подключаемся к RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5672, '/', pika.PlainCredentials('test', 'test')))
channel = connection.channel()

# Создаем очередь 'hello'
channel.queue_declare(queue='hello')

# Отправляем сообщение
message = 'Hello from SYSDB-32! This is test message'
channel.basic_publish(exchange='', routing_key='hello', body=message)
print(f" [x] Sent '{message}'")

connection.close()

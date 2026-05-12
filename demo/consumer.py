import pika

# Подключаемся к RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5672, '/', pika.PlainCredentials('test', 'test')))
channel = connection.channel()

def callback(ch, method, properties, body):
    print(f" [x] Received: {body.decode()}")

# Подписываемся на очередь 'hello'
channel.basic_consume(queue='hello', on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()

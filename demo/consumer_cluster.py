import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5672, '/', pika.PlainCredentials('test', 'test')))
channel = connection.channel()

def callback(ch, method, properties, body):
    print(f" [x] Received from HA cluster: {body.decode()}")

channel.basic_consume(queue='test_queue', on_message_callback=callback, auto_ack=True)

print(' [*] Waiting for messages from failover node (rmq02). Press CTRL+C to exit')
channel.start_consuming()

import pika

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost', 5671, '/', pika.PlainCredentials('test', 'test')))
channel = connection.channel()

channel.queue_declare(queue='test_queue')
message = 'HA Cluster Test Message - SYSDB-32'
channel.basic_publish(exchange='', routing_key='test_queue', body=message)
print(f" [x] Sent '{message}' to test_queue on rmq01")

connection.close()

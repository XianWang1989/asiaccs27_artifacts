import pika
import time

# Connection and channel setup
credentials = pika.PlainCredentials('guest', 'hardcoded_password')
parameters = pika.ConnectionParameters('localhost', 5672, '/', credentials)
connection = pika.BlockingConnection(parameters)
channel = connection.channel()

# Make sure the queue exists
queue_name = 'my_queue'
channel.queue_declare(queue=queue_name, durable=True)

try:
    while True:
        # Try to get a message from the queue
        method_frame, header_frame, body = channel.basic_get(queue=queue_name, auto_ack=True)

        if method_frame:
            print(f"Received message: {body.decode()}")
        else:
            print("No message in queue.")
        
        # Sleep to avoid tight loop
        time.sleep(1)

except KeyboardInterrupt:
    print("Stopped by user.")
finally:
    connection.close()

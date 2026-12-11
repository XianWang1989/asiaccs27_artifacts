import pika
import time

# Connect to RabbitMQ server
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Declare the queue (make sure the queue exists)
queue_name = 'test_queue'
channel.queue_declare(queue=queue_name, durable=True)

print("Polling for messages. Press Ctrl+C to stop.")

try:
    while True:
        # Get a message from the queue (non-blocking)
        method_frame, header_frame, body = channel.basic_get(queue=queue_name, auto_ack=True)

        if method_frame:
            print("Received message:", body.decode())
        else:
            print("No message in queue.")
        
        # Sleep to prevent busy-waiting
        time.sleep(1)

except KeyboardInterrupt:
    print("Stopping polling...")

finally:
    connection.close()

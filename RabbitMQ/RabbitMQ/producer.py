import pika
from datetime import datetime
import time

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)
channel = connection.channel()

channel.queue_declare(queue='cola_prueba')

for i in range(1, 11):
    fecha = datetime.now().strftime("%H:%M:%S")
    mensaje = f"Mensaje {i} - Yhony Cantos - {fecha}"
    
    channel.basic_publish(
        exchange='',
        routing_key='cola_prueba',
        body=mensaje
    )
    
    print("Enviado:", mensaje)
    time.sleep(0.3)

connection.close()

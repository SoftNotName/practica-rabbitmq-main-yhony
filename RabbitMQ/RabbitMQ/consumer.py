import pika
import time

def callback(ch, method, properties, body):
    print("Procesando:", body.decode())
    time.sleep(2)  # Simula procesamiento
    print("Mensaje procesado correctamente")
    
    # Enviar confirmación manual
    ch.basic_ack(delivery_tag=method.delivery_tag)

connection = pika.BlockingConnection(
    pika.ConnectionParameters('localhost')
)
channel = connection.channel()

channel.queue_declare(queue='cola_prueba')

channel.basic_consume(
    queue='cola_prueba',
    on_message_callback=callback,
    auto_ack=False
)

print("Esperando mensajes con ACK manual...")
channel.start_consuming()

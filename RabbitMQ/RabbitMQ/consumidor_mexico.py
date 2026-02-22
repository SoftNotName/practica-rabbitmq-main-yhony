import pika

def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters('localhost')
    )
    channel = connection.channel()

    channel.exchange_declare(
        exchange='logistica_global',
        exchange_type='topic'
    )

    result = channel.queue_declare(queue='', exclusive=True)
    cola = result.method.queue

    # mx.# → todo México
    channel.queue_bind(
        exchange='logistica_global',
        queue=cola,
        routing_key='mx.#'
    )

    print("🇲🇽 Gerente México esperando pedidos...")

    def callback(ch, method, properties, body):
        print(f"[MX] {method.routing_key} → {body.decode()}")

    channel.basic_consume(
        queue=cola,
        on_message_callback=callback,
        auto_ack=True
    )

    channel.start_consuming()

if __name__ == "__main__":
    main()

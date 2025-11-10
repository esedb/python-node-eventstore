from typing import TypeVar
from pika import BlockingConnection, ConnectionParameters
import json
from app.typ import Messenger
from app.config.rabbit_mq_config import RabbitMQConfig

T = TypeVar('T')

class RabbitMQMessenger(Messenger[T]):
    def __init__(self, config: RabbitMQConfig) -> None:
        # Initialize RabbitMQ connection with config
        self.config = config
        self.connection = BlockingConnection(
            ConnectionParameters(config.host)
        )
        self.channel = self.connection.channel()
        
        # Declare the queue
        self.channel.exchange_declare(exchange=config.exchange)
        self.channel.queue_declare(queue=config.queue)

    def start(self) -> None:
        """Start the messenger connection"""
        if not self.connection or self.connection.is_closed:
            self.connection = BlockingConnection(
                ConnectionParameters(host=self.config.host)
            )
            self.channel = self.connection.channel()

    def stop(self) -> None:
        """Close the messenger connection"""
        if self.connection and not self.connection.is_closed:
            self.connection.close()

    def send(self, message: T) -> None:
        """Send a message to the RabbitMQ queue"""
        if not self.connection or self.connection.is_closed:
            self.start()
            
        # Convert message to JSON string
        message_body = json.dumps(message)
        
        self.channel.basic_publish(
            exchange=self.config.exchange,
            routing_key=self.config.queue,
            body=message_body
        )
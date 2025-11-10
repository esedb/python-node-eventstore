from dataclasses import dataclass

@dataclass
class RabbitMQConfig:
    host: str
    exchange: str
    topic: str
    routingKey: str
    queue: str

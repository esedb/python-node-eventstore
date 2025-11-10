from app.event import EventBus, on_event
import logging
from typing import Any

logging.basicConfig(level=logging.INFO)

EVENT_NAME = 'TEST'

class EmitListenerCls:
    def __init__(self) -> None:
        self.name = 'Ese Bruno'
    @on_event(EVENT_NAME)
    async def process(self, payload: Any):
        logging.info(f"EVENT_NAME: {payload}, Name: { self.name }")

    @on_event(EVENT_NAME)
    async def process2(self, payload: Any):
        logging.info(f"EVENT_NAME 5: {payload}, Name: { self.name }")
    
    @on_event('TEST_2')
    async def process3(self, payload: Any):
        logging.info(f"EVENT_NAME 57: {payload}, Name: { self.name }")

def run_event_bus():
    bus = EventBus()
    bus.register_listener(EmitListenerCls())
    bus.emit(event=EVENT_NAME, payload={"test": "a test event"})
    bus.emit('TEST_2', {"name": "Bruno"})

    pass

if __name__ == '__main__':
    run_event_bus()
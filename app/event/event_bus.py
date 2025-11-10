from typing import Callable, Any, List, Dict, Type
from dataclasses import dataclass
from functools import wraps
import asyncio
import inspect
from app.exceptions import UnknownEventException
import inspect

# Key to store metadata on the class
_ON_EVENT_METADATA_KEY = "_on_event_metadata"

@dataclass
class OnEventInfo:
    event: str
    method: str
    def __init__(self, event: str, method: str):
        self.event = event
        self.method = method

    def __repr__(self):
        return f"OnEventInfo(event={self.event!r}, method={self.method!r})"

def on_event(event: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """
    Decorator factory. It registers event.
    """
    def decorator(method: Callable[..., Any]) -> Callable[..., Any]:
        @wraps(method)
        def wrapper(*args, **kwargs):
            return method(*args, **kwargs)

        metadata = OnEventInfo(event=event, method=method.__name__)
        setattr(wrapper, _ON_EVENT_METADATA_KEY, metadata)

        return wrapper

    return decorator

class EventBus(object):

    def __init__(self):
        self.listeners: Dict[str, List[Callable]] = { }
        pass

    def _get_event_info(self, instance: object) -> List[OnEventInfo]:
        metadata: List[OnEventInfo] = []
        for name, method in inspect.getmembers(instance, predicate=inspect.ismethod):
            if hasattr(method, _ON_EVENT_METADATA_KEY):
                metadata.append(getattr(method, _ON_EVENT_METADATA_KEY))
        return metadata
   
    # Registers a listener instance to handle specific events.
    # This method inspects the provided instance for methods decorated with event handlers
    # and registers them to handle corresponding events. Each event can have multiple listener
    # Args:
    #     instance (object): The instance containing event handler methods to be registered
    # Example:
    #     >>> class UserEventHandler:
    #     ...     @onEvent("user.created")
    #     ...     async def handle_user_created(self, data):
    #     ...         print(f"User created: {data}")
    #     ...
    #     >>> handler = UserEventHandler()
    #     >>> event_bus = EventBus()
    #     >>> event_bus.registerListener(handler)
    def register_listener(self, instance: object):
        eventInfoList: List[OnEventInfo] = self._get_event_info(instance=instance)
        for info in eventInfoList:
            # if self.listeners.get(infoEvent) != None:
            #     raise EventRegistrationException(f'Event "{infoEvent}" already existed')
            # else:
            if self.listeners.get(info.event) is None:
                self.listeners[info.event] = []
            listener: Callable = getattr(instance, info.method)
            self.listeners[info.event].append(listener)
        return
    
    
    # Emits an event with the specified payload to all registered listeners.
    # Args:
    #     event (str): The name of the event to emit
    #     payload (Any): The data/payload to be passed to the event listeners
    # Raises:
    #     UnknownEventException: If no listeners are registered for the given event name
    # Example:
    #     >>> event_bus = EventBus()
    #     >>> event_bus.emit("user.created", {"id": 1, "name": "John"})
    def emit(self, event: str, payload: object):
        listeners: List[Callable] | None = self.listeners.get(event)
        if listeners is None:
            raise UnknownEventException(f'There is no known event with this name "{event}"')
        for listener in listeners:
            if inspect.iscoroutinefunction(listener.__wrapped__):
                asyncio.run(listener(payload))
            else:
                listener(payload)
        return

    
        
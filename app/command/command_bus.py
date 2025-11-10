from typing import List, Type, Dict
from typing import TypeVar
from .icommand_handler import ICommandHandler
from .icommand import ICommand
import inspect
import asyncio

T = TypeVar('T')

class CommandBus(object):
    def __init__(self) -> None:
        self.handlers: Dict[str, List[ICommandHandler]]  = {} 
        pass

    def register_command_handler(self, handler: ICommandHandler):
        expected_command = handler.__expected_command__ # type: ignore
        if self.handlers.get(expected_command) is None:
            self.handlers[expected_command] = []
        self.handlers[expected_command].append(handler)
        pass
    
    def execute(self, command: ICommand):
        handlers = self.handlers.get(command.__class__.__name__)
        if handlers is None:
            raise Exception('No event handler registerd for this command')
        for handler in handlers:
            if inspect.iscoroutinefunction(handler.execute):
                asyncio.run(handler.execute(command=command))
            else:
                handler.execute(command=command)
        pass
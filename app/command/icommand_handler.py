from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Type
from .icommand import ICommand
from functools import wraps


def CommandHandler(type: Type[ICommand]):
    if issubclass(type, ICommand) is not True:
        raise Exception('Argument should be of "Type" ICommand')
    def decorator(cls):
        cls.__expected_command__ = type.__name__
        return cls
    return decorator



class ICommandHandler(ABC):
    @abstractmethod
    def execute(self, command: ICommand):
        pass
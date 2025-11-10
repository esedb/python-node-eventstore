from abc import ABC, abstractmethod
from typing import TypeVar, Generic

M = TypeVar('M')

class Messenger(ABC, Generic[M]):
    @abstractmethod
    def start():
        pass

    @abstractmethod
    def stop():
        pass

    @abstractmethod
    def send(message: M):
        pass
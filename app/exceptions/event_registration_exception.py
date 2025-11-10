class EventRegistrationException(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
    pass
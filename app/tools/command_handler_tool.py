from app.command import CommandHandler, ICommand, ICommandHandler, CommandBus

class TestCommand(ICommand):
    def __init__(self, name: str) -> None:
        self.name = name


@CommandHandler(TestCommand)
class TestCommandHandler(ICommandHandler):
    def __init__(self) -> None:
        pass

    def execute(self, command: TestCommand):
        print('command: =====operation========')


def run_command_bus():
    command_bus = CommandBus()
    command_bus.register_command_handler(TestCommandHandler())
    command_bus.execute(TestCommand(name='Vikario'))
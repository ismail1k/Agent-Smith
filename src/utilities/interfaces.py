import sys
import asyncio
from abc import ABC, abstractmethod
from dotenv import load_dotenv
from argparse import ArgumentParser
from src.utilities.exceptions import ConsoleException, ServiceException


class Console(ABC):
    def __init__(self, description: str):
        try:
            load_dotenv()
            self.argparse = ArgumentParser(description=description)
            try:
                # asyncio.run(self.handle())
                self.handle()
            except KeyboardInterrupt:
                raise ConsoleException('KeyboardInterrupt')
                sys.exit(1)
            except FileNotFoundError as exception:
                raise ConsoleException(exception)
                sys.exit(1)
            except PermissionError as exception:
                raise ConsoleException(exception)
                sys.exit(1)
        except (ConsoleException, ServiceException) as exception:
            print(exception)
            sys.exit(1)

    @abstractmethod
    # async def handle(self) -> None:
    def handle(self) -> None:
        pass


class Service(ABC):
    def __init__(self):
        pass

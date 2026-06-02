from abc import ABC
from abc import abstractmethod


class BaseXMLBuilder(ABC):

    @abstractmethod
    def build(self):
        pass
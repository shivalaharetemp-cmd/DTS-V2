from abc import ABC
from abc import abstractmethod


class ValidationRule(ABC):

    @abstractmethod
    def validate(self, data):
        pass
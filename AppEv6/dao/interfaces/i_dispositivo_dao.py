from abc import ABC, abstractmethod

class IDispositivoDAO(ABC):

    @abstractmethod
    def create_device(self, dispositivo):
        pass

    @abstractmethod
    def get_device(self, id_dispositivo):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def update(self, dispositivo):
        pass

    @abstractmethod
    def delete_device(self, id_dispositivo):
        pass

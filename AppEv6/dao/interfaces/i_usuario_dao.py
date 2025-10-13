from abc import ABC, abstractmethod
from typing import Optional, List
from dominio.usuario import Usuario

class IUsuarioDAO(ABC):

    @abstractmethod
    def create(self, usuario: Usuario) -> int:
        pass

    @abstractmethod
    def get_user(self, id_usuario: int) -> Optional[Usuario]:
        pass

    @abstractmethod
    def get_by_email(self, email: str) -> Optional[Usuario]:
        pass

    @abstractmethod
    def get_all(self) -> List[Usuario]:
        pass

    @abstractmethod
    def update(self, usuario: Usuario) -> bool:
        pass

    @abstractmethod
    def delete(self, id_usuario: int) -> bool:
        pass

    @abstractmethod
    def update_rol_user(self, id_usuario: int, nuevo_rol: str) -> bool:
        pass

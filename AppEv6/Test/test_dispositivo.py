import pytest
from AppEv6.dominio.dispositivo import Dispositivo

def test_encender_apagar_dispositivo():
    dispositivo = Dispositivo(0,"TV salon","Television", "Samsung","apagado",1, None)
    dispositivo.encender()
    assert dispositivo.estado == "encendido"
    dispositivo.apagar()
    assert dispositivo.estado == "apagado"

#python -m pytest Test/test_dispositivo.py -v
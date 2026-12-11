import base64

class Funcs():
    def __init__(self) -> None:
        pass

    def coder(text):
        bits = text.encode('utf-8')
        bytes64 = base64.b64decode(bits)
        salida = bytes64.decode('utf-8')
        return salida

    def decoder(text):
        try:
            bits = text.encode('utf-8')
            bytes64 = base64.b64decode(bits)
            salida = bytes64.decode('utf-8')
            return salida
        except base64.binascii.Error:
            return "Error: El texto no está en formato Base64 valido"
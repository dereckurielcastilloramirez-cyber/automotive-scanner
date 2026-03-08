import obd

class OBDConnection:
    def __init__(self):
        self.connection = None

    def connect_wifi(self):
        try:
            # Añadimos fast=False para que no se rinda rápido si el coche tarda en responder
            # Añadimos timeout para dar tiempo a los protocolos viejos (como el del Pontiac)
            self.connection = obd.OBD("socket://192.168.0.10:35000", fast=False, timeout=30)
            
            if self.connection.is_connected():
                # Imprimir en consola qué protocolo detectó (ayuda a debuguear)
                print(f"[*] Protocolo detectado: {self.connection.protocol_name()}")
                return True
            return False
        except Exception as e:
            print(f"[-] Error de conexión: {e}")
            return False

    def disconnect(self):
        if self.connection:
            self.connection.close()
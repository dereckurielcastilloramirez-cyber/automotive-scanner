import obd
from ai_diagnosis import analyze_obd_data


def scan_codes(conn):

    connection = conn.connection

    cmd = obd.commands.GET_DTC

    response = connection.query(cmd)

    if response.is_null():

        return {
            "codes": [],
            "diagnosis": "No se detectaron códigos de falla."
        }

    codes = response.value

    if not codes:

        return {
            "codes": [],
            "diagnosis": "No se detectaron códigos de falla."
        }

    vehicle = "Vehículo conectado"

    diagnosis = analyze_obd_data(vehicle, codes)

    return {
        "codes": codes,
        "diagnosis": diagnosis
    }
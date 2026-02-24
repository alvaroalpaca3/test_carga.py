import gspread
from oauth2client.service_account import ServiceAccountCredentials
import streamlit as st # Usaremos los secrets de streamlit
from datetime import datetime

# Conexión usando los Secrets que ya configuraste
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds_dict = st.secrets["gcp_service_account"]
creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
client = gspread.authorize(creds)

sheet = client.open("GestionDiaria").sheet1

# Simular 40 filas para un vendedor
def ejecutar_test():
    fecha_hoy = datetime.now().strftime("%d/%m/%Y")
    hora_hoy = datetime.now().strftime("%H:%M:%S")
    
    # Datos de prueba (puedes cambiarlos por uno real de tu lista)
    dni = "99999999"
    nombre = "VENDEDOR TEST"
    zonal = "LIMA"
    supervisor = "SUPERVISOR TEST"
    
    registros = []
    for i in range(40):
        fila = [
            f"{fecha_hoy} {hora_hoy}", zonal, f"'{dni}", nombre, supervisor,
            "VENTA FIJA", "N/A", f"CLIENTE {i}", "'12345678", 
            "DIRECCION", "N/A", "'999888777", "N/A", 
            "BA", "N/A", "'PED-00", "NO", "N/A", "N/A", "N/A", 
            fecha_hoy, hora_hoy
        ]
        registros.append(fila)
    
    sheet.append_rows(registros, value_input_option='USER_ENTERED')
    print("✅ 40 Registros cargados.")

if __name__ == "__main__":
    ejecutar_test()


import streamlit as st
import pandas as pd
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

# Configuración API
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds_dict = st.secrets["gcp_service_account"]
creds = ServiceAccountCredentials.from_json_keyfile_dict(creds_dict, scope)
client = gspread.authorize(creds)

spreadsheet = client.open("Milo Store Formulario")
sheet = spreadsheet.worksheet("Ingreso Diario")

st.set_page_config(page_title="Formulario Milo Store", page_icon="🛍️", layout="centered")

st.markdown(
    """
    <style>
        .stApp {
            background-color: #fff9f7;
            font-family: 'Arial';
        }
        .title {
            color: #964B00;
            text-align: center;
        }
    </style>
    """,
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns([1,3,1])
with col2:
    st.image("Milo store.png", use_column_width=True)

st.markdown("<h2 class='title'>Formulario de Ventas - Milo Store</h2>", unsafe_allow_html=True)
st.write("---")

with st.form("formulario_milo"):
    fecha = st.date_input("Fecha")
    notas = st.text_area("Notas")
    id_articulo = st.selectbox("ID del artículo", [
        "A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2", "C3", "D1", "D2", "D3",
        "E1", "E2", "E3", "F1", "F2", "F3", "G1", "G2", "G3", "H1", "H2", "H3",
        "I1", "I2", "I3", "J1", "J2", "J3"
    ])
    precio = st.number_input("Precio", min_value=0.0, format="%.2f")
    unidades = st.number_input("Unidades", min_value=1)
    tipo_pago = st.selectbox("Tipo / Forma de pago", [
        "Aritos", "Anillos", "Collar", "Pulsera", "Gafas", "Accesorios p/pelo",
        "Cintos", "Carteras/Piedras", "Ropa y Neceseres", "Varios"
    ])
    enviar = st.form_submit_button("Guardar")

if enviar:
    nueva_fila = [
        fecha.strftime("%d/%m/%Y"), notas, id_articulo, "", precio, unidades, "", "", "", tipo_pago
    ]
    sheet.append_row(nueva_fila, value_input_option="USER_ENTERED")
    st.success("✅ ¡Datos guardados correctamente!")

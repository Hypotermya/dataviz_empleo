import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

# ===============================
# CONFIGURACIÓN DE LA PÁGINA
# ===============================
st.set_page_config(page_title="Mapa Empleo Formal", page_icon="🗺️", layout="wide")

st.title("🗺️ Mapa Interactivo del Empleo Formal en Colombia")
st.markdown("""
Este mapa interactivo muestra la distribución geográfica del **empleo formal en Colombia**, 
concentrándose en el **valor registrado por departamento**.  
Puedes filtrar por categoría para explorar diferencias entre grupos.
""")

df = st.session_state.get("df", None)

# ===============================
# FILTRO POR CATEGORÍA
# ===============================
categorias = df["Categoría"].unique()
categoria_seleccionada = st.sidebar.selectbox("📊 Filtrar por Categoría:", options=["Todas"] + list(categorias))

if categoria_seleccionada != "Todas":
    df = df[df["Categoría"] == categoria_seleccionada]

# ===============================
# CREAR MAPA FOLIUM
# ===============================
# Coordenadas centrales de Colombia
centro = [4.5709, -74.2973]
m = folium.Map(location=centro, zoom_start=5)

# Añadir marcadores por cada departamento
for _, row in df.iterrows():
    tooltip_text = f"""
    <b>Departamento:</b> {row['Departamento']}<br>
    <b>Categoría:</b> {row['Categoría']}<br>
    <b>Valor:</b> {row['Valor']:.4f}
    """
    folium.CircleMarker(
        location=[row['Latitud'], row['Longitud']],
        radius=10 + (row['Valor'] * 10),  # tamaño proporcional al valor
        color="blue",
        fill=True,
        fill_color="blue",
        fill_opacity=0.6,
        tooltip=tooltip_text
    ).add_to(m)

# ===============================
# MOSTRAR MAPA EN STREAMLIT
# ===============================
st.subheader("📍 Visualización Geográfica")
st_data = st_folium(m, width=1200, height=600)



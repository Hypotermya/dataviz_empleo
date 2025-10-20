import streamlit as st
import pandas as pd
from PIL import Image

# ===============================
# CONFIGURACIÓN DE LA PÁGINA
# ===============================
st.set_page_config(
    page_title="Empleo Formal en Colombia",
    page_icon="🇨🇴",
    layout="wide"
)

# ===============================
# ENCABEZADO / PORTADA
# ===============================
st.title("📊 Análisis del Empleo Formal en Colombia")
st.markdown("""
Esta aplicación interactiva permite **visualizar y analizar datos sobre el empleo formal en Colombia**, 
usando información georreferenciada por departamento.

El objetivo principal es **explorar tendencias, distribución geográfica y características del empleo formal** 
en diferentes regiones del país.
""")

# ===============================
# IMAGEN ILUSTRATIVA
# ===============================
try:
    imagen = Image.open("img/empleo_colombia.jpg")  # agrega la imagen en /img
    st.image(imagen, use_container_width=True, caption="Empleo formal en Colombia")
except:
    st.info("💡 Puedes agregar una imagen alusiva al empleo en la carpeta `img/` para mostrarla aquí.")

# ===============================
# CARGA DE DATOS
# ===============================
@st.cache_data
def cargar_datos():
    url = "empleo_formal.csv"  # Ajusta el nombre exacto de tu dataset
    df = pd.read_csv(url)
    return df
st.session_state.df = cargar_datos()

df = st.session_state.get("df", None)

# ===============================
# EXPLORACIÓN BÁSICA
# ===============================
st.subheader("🧾 Vista general de los datos")

# Mostrar primeras filas
st.dataframe(df.head(), use_container_width=True)

# Información básica
st.markdown(f"**Número de filas:** {df.shape[0]}  |  **Número de columnas:** {df.shape[1]}")

# ===============================
# DESCRIPCIÓN DE COLUMNAS RELEVANTES
# ===============================
st.markdown("""
### 📌 Descripción de variables
- **ID:** Identificador único de cada registro.  
- **Departamento:** División administrativa de Colombia.  
- **Latitud / Longitud:** Coordenadas geográficas del departamento.  
- **Categoría:** Clasificación del registro (por ejemplo, tipo de actividad económica o sector).  
- **Valor:** Indicador numérico asociado al empleo formal (porcentaje, índice o métrica calculada).  
""")

# ===============================
# RESUMEN DE LAS PÁGINAS
# ===============================
st.markdown("---")
st.markdown("## 🧭 Navegación")
st.markdown("""
- 📍 **Mapa:** Visualiza la distribución geográfica del empleo formal por departamento.  
- 📈 **Tablas:** Explora estadísticas descriptivas y filtradas de los datos.  
""")

st.success("Usa el menú lateral para navegar entre las secciones de la app.")
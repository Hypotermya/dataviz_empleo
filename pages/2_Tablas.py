import streamlit as st
import pandas as pd

# ===============================
# CONFIGURACIÓN DE LA PÁGINA
# ===============================
st.set_page_config(page_title="Tablas Empleo Formal", page_icon="📊", layout="wide")

st.title("📊 Análisis Tabular del Empleo Formal en Colombia")
st.markdown("""
En esta sección puedes **explorar los datos en detalle**, aplicar filtros dinámicos y 
consultar estadísticas descriptivas por departamento y categoría.
""")

# ===============================
# CARGA DE DATOS (desde session_state o cache)
# ===============================
df = st.session_state.df


# ===============================
# SIDEBAR – FILTROS
# ===============================
st.sidebar.header("📌 Filtros")

# Filtro por departamento
departamentos = sorted(df["Departamento"].unique())
departamento_sel = st.sidebar.multiselect(
    "Selecciona Departamentos:",
    options=departamentos,
    default=departamentos  # por defecto todos
)

# Filtro por categoría
categorias = sorted(df["Categoría"].unique())
categoria_sel = st.sidebar.multiselect(
    "Selecciona Categorías:",
    options=categorias,
    default=categorias
)

# ===============================
# APLICAR FILTROS
# ===============================
df_filtrado = df[
    (df["Departamento"].isin(departamento_sel)) &
    (df["Categoría"].isin(categoria_sel))
]

st.subheader("📋 Datos Filtrados")
st.dataframe(df_filtrado, use_container_width=True)

st.markdown(f"**Total de registros filtrados:** {df_filtrado.shape[0]}")

# ===============================
# ESTADÍSTICAS DESCRIPTIVAS
# ===============================
st.subheader("📈 Estadísticas Descriptivas")

# Solo sobre columnas numéricas (por ahora 'Valor')
df_stats = df_filtrado[["Valor"]].describe().T
st.table(df_stats)

# ===============================
# DESCARGA DE DATOS
# ===============================
st.subheader("⬇️ Exportar Datos Filtrados")

csv = df_filtrado.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Descargar CSV",
    data=csv,
    file_name="empleo_formal_filtrado.csv",
    mime="text/csv",
    use_container_width=True
)
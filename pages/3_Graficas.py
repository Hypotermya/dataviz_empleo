import streamlit as st
import pandas as pd
import plotly.express as px
import matplotlib.pyplot as plt

# ===============================
# CONFIGURACIÓN DE LA PÁGINA
# ===============================
st.set_page_config(page_title="Gráficas Empleo Formal", page_icon="📈", layout="wide")

st.title("📈 Visualizaciones del Empleo Formal en Colombia")
st.markdown("""
En esta sección encontrarás diferentes **gráficos interactivos y estáticos** 
para analizar la distribución del **empleo formal** por departamento y categoría.
""")

# ===============================
# CARGA DE DATOS
# ===============================
if "df" in st.session_state:
    df = st.session_state.df
else:
    @st.cache_data
    def cargar_datos():
        url = "https://raw.githubusercontent.com/Kalbam/Datos_DATAVIZ/main/Empleo_formal_Colombia.csv"
        return pd.read_csv(url)
    df = cargar_datos()
    st.session_state.df = df

# ===============================
# SIDEBAR – FILTROS
# ===============================
st.sidebar.header("📌 Filtros para gráficos")

# Filtro por categoría
categorias = sorted(df["Categoría"].unique())
categoria_sel = st.sidebar.multiselect(
    "Selecciona Categorías:",
    options=categorias,
    default=categorias
)

# Filtro por departamento
departamentos = sorted(df["Departamento"].unique())
departamento_sel = st.sidebar.multiselect(
    "Selecciona Departamentos:",
    options=departamentos,
    default=departamentos
)

# ===============================
# APLICAR FILTROS
# ===============================
df_filtrado = df[
    (df["Categoría"].isin(categoria_sel)) &
    (df["Departamento"].isin(departamento_sel))
]

# ===============================
# GRÁFICO 1 – Barras (Plotly)
# ===============================
st.subheader("📊 Distribución del Valor por Departamento")

# Agrupar para sumar valores por departamento
df_barras = df_filtrado.groupby("Departamento", as_index=False)["Valor"].mean().sort_values("Valor", ascending=False)

fig_bar = px.bar(
    df_barras,
    x="Departamento",
    y="Valor",
    color="Departamento",
    title="Promedio del Valor por Departamento",
    labels={"Valor": "Valor promedio", "Departamento": "Departamento"}
)
fig_bar.update_layout(xaxis_tickangle=-45)

st.plotly_chart(fig_bar, use_container_width=True)

# ===============================
# GRÁFICO 2 – Pastel (Plotly)
# ===============================
st.subheader("🥧 Proporción por Categoría")

df_pie = df_filtrado.groupby("Categoría", as_index=False)["Valor"].mean()

fig_pie = px.pie(
    df_pie,
    names="Categoría",
    values="Valor",
    title="Promedio del Valor por Categoría",
    hole=0.3
)
st.plotly_chart(fig_pie, use_container_width=True)

# ===============================
# GRÁFICO 3 – Boxplot (Matplotlib)
# ===============================
st.subheader("📉 Distribución del Valor (Boxplot)")

# Preparar figura
fig, ax = plt.subplots(figsize=(10, 5))
df_filtrado.boxplot(column="Valor", by="Categoría", ax=ax, grid=False)
plt.suptitle("")  # quitar título automático de pandas
plt.title("Distribución del Valor por Categoría")
plt.ylabel("Valor")
plt.xlabel("Categoría")
plt.xticks(rotation=0)

st.pyplot(fig)
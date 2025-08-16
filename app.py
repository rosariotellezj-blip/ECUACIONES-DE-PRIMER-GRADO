import streamlit as st
import random

# --- Configuración inicial ---
st.set_page_config(page_title="Ecuaciones de 1er grado", page_icon="🧮")

st.title("🧮 Resolución de ecuaciones de primer grado")
st.write("Resuelve la ecuación y escribe tu respuesta para 'x'.")

# --- Función para generar una ecuación ---
def generar_ecuacion():
    a = random.randint(1, 10)
    b = random.randint(-10, 10)
    x = random.randint(-10, 10)
    c = a * x + b
    return a, b, c, x

# --- Inicializar sesión ---
if "ecuacion" not in st.session_state:
    st.session_state["ecuacion"] = generar_ecuacion()
if "mensaje" not in st.session_state:
    st.session_state["mensaje"] = ""

a, b, c, solucion = st.session_state["ecuacion"]

# Mostrar la ecuación
ecuacion_str = f"{a}x + {b} = {c}" if b >= 0 else f"{a}x - {abs(b)} = {c}"
st.latex(ecuacion_str)

# Entrada del usuario
respuesta = st.number_input("Tu respuesta para x:", step=1.0, format="%.2f")

# Botón para verificar respuesta
if st.button("Verificar respuesta"):
    if abs(respuesta - solucion) < 1e-6:
        st.session_state["mensaje"] = "✅ ¡Correcto!"
    else:
        st.session_state["mensaje"] = f"❌ Incorrecto. La solución era: x = {solucion}"

# Botón para nuevo ejercicio
if st.button("Nuevo ejercicio"):
    st.session_state["ecuacion"] = generar_ecuacion()
    st.session_state["mensaje"] = ""

# Mostrar el mensaje
if st.session_state["mensaje"]:
    st.write(st.session_state["mensaje"])

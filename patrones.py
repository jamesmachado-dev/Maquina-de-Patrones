import streamlit as st

# 1. Definición de las imágenes binarias (3x3)
imagenes = {
    "T - Original": [[1, 1, 1], [0, 1, 0], [0, 1, 0]],
    "T - Ancha": [[1, 1, 1], [1, 1, 1], [0, 1, 0]],
    "T - Desplazada": [[0, 1, 1], [0, 1, 0], [0, 1, 0]],
    "No T - Cruz": [[0, 1, 0], [1, 1, 1], [0, 1, 0]],
    "No T - Línea": [[1, 1, 1], [0, 0, 0], [0, 0, 0]],
    "No T - Cuadrado": [[1, 1, 1], [1, 0, 1], [1, 1, 1]],
}

st.title("Máquina de Reconocimiento de Patrones (Letra T)")

# 2. Configuración de Pesos (Sistema de "perillas")
st.sidebar.header("Ajuste de Pesos (Matriz 3x3)")
pesos = []
for i in range(3):
    fila_pesos = []
    cols = st.sidebar.columns(3)
    for j in range(3):
        # Valor inicial sugerido por la tarea: fila 1 positivos, el resto negativos/bajos
        val_inicial = 2 if i == 0 else -1
        p = cols[j].number_input(f"W {i},{j}", value=val_inicial, step=1, key=f"w{i}{j}")
        fila_pesos.append(p)
    pesos.append(fila_pesos)

# 3. Selección de Imagen
opcion = st.selectbox("Selecciona una imagen para probar:", list(imagenes.keys()))
matriz_img = imagenes[opcion]

# Mostrar la imagen seleccionada visualmente
st.subheader("Imagen seleccionada:")
st.write(matriz_img)

# 4. Cálculo del Puntaje (Fórmula: y = Σ w_i * x_i)
# Multiplicamos cada pixel por su peso y sumamos
puntaje_total = 0
for i in range(3):
    for j in range(3):
        puntaje_total += matriz_img[i][j] * pesos[i][j]

# 5. Mostrar Resultados
st.divider()
st.metric(label="Puntaje Total Obtenido", value=puntaje_total)

if puntaje_total > 3: # Threshold arbitrario para el ejemplo
    st.success("¡La máquina cree que es una T!")
else:
    st.error("La máquina cree que NO es una T.")

st.info("Intenta ajustar los pesos laterales para que las imágenes 'No T' den puntajes bajos.")
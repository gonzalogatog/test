import streamlit as st

# 1. EL ARCHIVADOR (Nuestra base de datos de preguntas)
# Cada bloque entre { } es una pregunta distinta. Cada pregunta es un diccionario de 3 entradas (texto, opciones, correcta).
# Creamos la lista de preguntas:
preguntas = [
    {
        "texto": "1️⃣¿Cuál es el lenguaje de programación que estamos usando?",
        "opciones": ["Java", "Python", "C++", "JavaScript", ""],
        "correcta": "Python"
    },
    {
        "texto": "2️⃣¿Qué comando se usa para ejecutar una app de Streamlit?",
        "opciones": ["python run", "streamlit run", "start streamlit", ""],
        "correcta": "streamlit run"
    },
    {
        "texto": "3️⃣¿En qué año se lanzó la Web 1.0?",
        "opciones": ["1983", "1990", "2005", ""],
        "correcta": "1990"
    },
    {
        "texto": "4️⃣¿Qué comando se usa para pedir datos al usuario?",
        "opciones": ["", "read()", "input()", "count()"],
        "correcta": "input()"
    },
    {
        "texto": "5️⃣¿Qué comando se usa para obtener la longitud de una lista o texto?",
        "opciones": ["", "size()", "len()", "count()"],
        "correcta": "len()"
    },
    {
        "texto": "6️⃣¿Qué palabra se usa para crear un bucle que recorre elementos?",
        "opciones": ["", "for", "loop", "each"],
        "correcta": "for"
    },
]

# Configuración visual de la página
st.title("🎓Examen Interactivo de Programación")
st.write("Responde a las preguntas y pulsa el botón al final para saber tu nota.")

# 2. EL FORMULARIO (Agrupamos todo para que no se recargue la web a cada clic)
# Eso se consigue con el comando with

with st.form("quiz_form"):

    # Aquí guardaremos las respuestas que elija el alumno. Será una lista.
    respuestas_usuario = []
   
    # Recorremos el archivador usando un bucle 'for' para crear las preguntas
    for pregunta in preguntas:
        st.subheader(pregunta["texto"]) # Ponemos el texto de la pregunta

        # Creamos los botones de opción (radio)
        eleccion = st.radio("Elige una opción:", pregunta["opciones"], key=pregunta["texto"])

        # Guardamos la elección en nuestra lista usando append ()
        respuestas_usuario.append(eleccion)
        st.write("---") # Una línea para separar preguntas

    # Botón obligatorio para cerrar el formulario
    boton_enviar = st.form_submit_button("Entregar Examen")

# 3. LA CORRECCIÓN (Solo ocurre cuando pulsamos el botón)
if boton_enviar:
    aciertos = 0
    errores = 0
    # Total es número de preguntas (usa el método len)
    total = len(preguntas)

    for i in range(total):
        if respuestas_usuario[i] == "":
            continue 
        elif respuestas_usuario[i] == preguntas[i]["correcta"]:
            aciertos += 1
        else:
            errores += 1

    # Calculamos la nota sobre 10
    puntuacion_bruta = aciertos - (errores * 0.25)
    nota = round((puntuacion_bruta / total) * 10, 2)

    if nota < 0:
        nota=0

    # Mostramos el resultado con colores
    st.divider()
    st.header(f"Resultado final: {nota} / 10")

    if nota <2:
        st.error("Muy insuficiente❌, necesitas estudiar mucho más")
    elif 2<=nota<5:
        st.error("Insuficiente, te falta estudiar un poco mas para aprobar")


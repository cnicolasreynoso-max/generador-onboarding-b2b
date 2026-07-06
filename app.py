import streamlit as st
from openai import OpenAI

# 1. Configuración inicial de la página
st.set_page_config(page_title="Generador de Onboarding B2B", page_icon="📦")

# Título y Descripción requeridos por la consigna
st.title("Generador de Email de Onboarding B2B")
st.write("Esta herramienta ayuda a los analistas a generar automáticamente el correo de bienvenida y solicitud de datos técnicos para nuevos clientes, basado en su perfil operativo.")

# 2. Sección "Cómo funciona" requerida por la consigna
with st.expander("ℹ️ ¿Cómo funciona este producto?"):
    st.write("""
    1. Ingresá la clave de API de OpenAI en la barra lateral.
    2. Completá los datos del cliente (Rubro y Nivel de Operación).
    3. Hacé clic en 'Generar Correo de Onboarding'.
    4. La IA procesará las características y devolverá un correo formal estructurado con la lista de requerimientos técnicos exactos que el cliente debe completar.
    """)

# 3. Interfaz lateral para la API KEY
st.sidebar.header("Configuración")
api_key = st.sidebar.text_input("Ingresá tu API Key de OpenAI", type="password")

# 4. Formulario de entrada de datos (Inputs)
st.subheader("Datos del Nuevo Cliente")
col1, col2 = st.columns(2)

with col1:
    rubro = st.selectbox("Rubro del Cliente", ["Comercio electrónico", "Farma", "Retail", "Tecnología", "Otro"])
    nombre_empresa = st.text_input("Nombre de la Empresa", placeholder="Ej: Logística Sur")

with col2:
    volumen = st.selectbox("Volumen de Operación", ["Bajo", "Medio", "Alto", "Masivo"])
    modulos = st.multiselect("Módulos Contratados", ["Despacho", "Seguimiento", "Almacenamiento", "Facturación"])

# 5. Botón de acción requerido por la consigna
if st.button("Generar Correo de Onboarding"):
    if not api_key:
        st.error("Por favor, ingresá tu API Key de OpenAI en la barra lateral.")
    elif not nombre_empresa or not modulos:
        st.warning("Completá el nombre de la empresa y seleccioná al menos un módulo.")
    else:
        # 6. Prompt inicial con salida dirigida
        prompt = f"""
        Actúa como un Analista de Customer Experience Senior en una plataforma logística.
        El cliente {nombre_empresa} del rubro {rubro} con un volumen de operación {volumen} ha contratado los siguientes módulos: {', '.join(modulos)}.
        
        Tu tarea es redactar un correo electrónico formal de bienvenida. 
        El correo debe tener una estructura clara y contener EXCLUSIVAMENTE lo siguiente:
        1. Saludo inicial formal.
        2. Un párrafo breve explicando que necesitamos ciertos datos para configurar su cuenta.
        3. Una lista de viñetas (bullet points) con los campos de datos exactos y técnicos que necesitamos que el cliente nos provea para configurar ESOS módulos en particular.
        4. Despedida formal.
        
        No agregues texto adicional fuera del cuerpo del correo.
        """
        
        with st.spinner("Generando estructura del onboarding..."):
            try:
                # Nueva sintaxis de OpenAI (>= 1.0.0)
                client = OpenAI(api_key=api_key)
                
                response = client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[
                        {"role": "system", "content": "Eres un asistente experto en integraciones logísticas B2B."},
                        {"role": "user", "content": prompt}
                    ],
                    temperature=0.4
                )
                
                # Extraer la respuesta (nueva sintaxis)
                resultado = response.choices[0].message.content
                
                st.success("¡Correo generado exitosamente!")
                st.markdown("### Resultado:")
                # Mostrar el resultado final
                st.text_area("Copiá este texto para tu correo:", value=resultado, height=350)
                
            except Exception as e:
                st.error(f"Hubo un error de conexión con la IA: {e}")
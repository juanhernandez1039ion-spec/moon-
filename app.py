import streamlit as st

st.set_page_config(page_title="Sombras del Bosque", page_icon="🌙")

st.title("🌙 Sombras del Bosque")
st.write("Una historia donde no todos son lo que parecen...")

if "escena" not in st.session_state:
    st.session_state.escena = "inicio"

if st.session_state.escena == "inicio":
    st.write("Despiertas en un bosque oscuro... 🌲")
    st.write("Una chica aparece frente a ti.")
    st.write("👧 Luna: 'Por fin despertaste...'")

    if st.button("¿Quién eres?"):
        st.session_state.escena = "luna"
    if st.button("Salir corriendo"):
        st.session_state.escena = "sombra"

elif st.session_state.escena == "luna":
    st.write("👧 Luna: 'No confíes en lo que veas aquí...'")
    if st.button("Confiar en Luna"):
        st.session_state.escena = "confianza"
    if st.button("No confiar"):
        st.session_state.escena = "sombra"

elif st.session_state.escena == "sombra":
    st.write("Una sombra aparece detrás de ti... 👁️")
    st.error("💀 La sombra te alcanza. PERDISTE")
    if st.button("Reintentar"):
        st.session_state.escena = "inicio"

elif st.session_state.escena == "confianza":
    st.write("Luna te guía hacia una luz...")
    st.success("✨ ESCAPASTE, PERO... ¿era real?")
    if st.button("Jugar otra vez"):
        st.session_state.escena = "inicio"

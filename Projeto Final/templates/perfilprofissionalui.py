import streamlit as st
from service import Service
import time

class PerfilProfissionalUI:
    def profissional_main():
        st.header(":red[Meus Dados]")
        op = Service.profissional_listar_id(st.session_state["usuario_id"])
        nome = st.text_input("Informe o novo nome", op.get_nome())
        email = st.text_input("Informe o novo e-mail", op.get_email())
        especialidades = list(Service.SERVICOS_POR_ESPECIALIDADE)
        especialidade = st.selectbox(
            "Informe a nova especialidade",
            especialidades,
            index=(
                especialidades.index(op.get_especialidade())
                if op.get_especialidade() in especialidades
                else None
            ),
        )
        senha = st.text_input("Informe a nova senha", op.get_senha(), type="password")
        if op.get_foto():
            st.image(op.get_foto(), width=150, caption="Foto atual")
        foto = st.file_uploader(
            "Escolher nova foto (opcional)",
            type=["jpg", "jpeg", "png"],
            help="Clique em Procurar arquivos para substituir a foto atual.",
            key=f"profissional_foto_perfil_{op.get_id()}",
        )
        if foto:
            st.image(foto, width=150, caption="Pré-visualização da nova foto")
        if st.button("Atualizar", type="primary"): 
            try:
                id = op.get_id()
                Service.profissional_atualizar(
                    id, nome, email, especialidade, senha,
                    foto.getvalue() if foto else None,
                )
                st.success("Profissional atualizado com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
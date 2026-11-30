import streamlit as st
from service import Service
import time

class AbrirContaUI:
    def main():
        st.header(":red[Abrir nova conta:]")
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        foto = st.file_uploader(
            "Adicionar foto ao cadastro",
            type=["jpg", "jpeg", "png"],
            help="Clique em Procurar arquivos para escolher uma foto JPG ou PNG.",
            key="cliente_foto_abrir_conta",
        )
        if foto:
            st.image(foto, width=150, caption="Pré-visualização da foto")
        if st.button("Cadastrar", type="primary"):
            try:
                Service.cliente_inserir(
                    nome, email, fone, senha, foto.getvalue() if foto else None
                )
                st.success("Conta criada com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
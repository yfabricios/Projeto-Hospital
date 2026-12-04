import streamlit as st
import pandas as pd
import time
from service import Service

class ManterProfissionalUI:
    def main():
        st.header(":red[Cadastro de Profissionais]")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterProfissionalUI.listar()
        with tab2: ManterProfissionalUI.inserir()
        with tab3: ManterProfissionalUI.atualizar()
        with tab4: ManterProfissionalUI.excluir()

    def listar():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            list_dic = []
            for obj in profissionais: list_dic.append(obj.to_dict())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        especialidade = st.selectbox("Informe a especialidade", list(Service.SERVICOS_POR_ESPECIALIDADE),)
        senha = st.text_input("Informe a senha", type="password")
        foto = st.file_uploader(
            "Adicionar foto do profissional",
            type=["jpg", "jpeg", "png"],
            help="Clique em Procurar arquivos para escolher uma foto JPG ou PNG.",
            key="profissional_foto_inserir",
        )
        if foto:
            st.image(foto, width=150, caption="Pré-visualização da foto")
        if st.button("Inserir", type="primary"):
            try:
                Service.profissional_inserir(nome, email, especialidade, senha, foto.getvalue() if foto else None)
                st.success("Profissional inserido com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)

    def atualizar():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            op = st.selectbox("Atualização de Profissionais", profissionais)
            nome = st.text_input("Informe o novo nome", op.get_nome())
            email = st.text_input("Informe o novo email", op.get_email())
            especialidades = list(Service.SERVICOS_POR_ESPECIALIDADE)
            especialidade = st.selectbox(
                "Informe a nova especialidade",
                especialidades,
                index=(
                    especialidades.index(op.get_especialidade())
                    if op.get_especialidade() in especialidades
                    else None
                ),)
            senha = st.text_input("Nova senha", op.get_senha(), type="password")
            if op.get_foto():
                st.image(op.get_foto(), width=150, caption="Foto atual")
            foto = st.file_uploader(
                "Escolher nova foto (opcional)",
                type=["jpg", "jpeg", "png"],
                help="Clique em Procurar arquivos para substituir a foto atual.",
                key=f"profissional_foto_atualizar_{op.get_id()}",
            )
            if foto:
                st.image(foto, width=150, caption="Pré-visualização da nova foto")

            if st.button("Atualizar", type="primary"):
                try:
                    id = op.get_id()
                    Service.profissional_atualizar(id, nome, email, especialidade, senha, foto.getvalue() if foto else None)
                    st.success("Profissional atualizado com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

    def excluir():
        profissionais = Service.profissional_listar()
        if len(profissionais) == 0: st.write("Nenhum profissional cadastrado")
        else:
            op = st.selectbox("Exclusão de Profissionais", profissionais)
            if st.button("Excluir", type="primary"):
                try:
                    id = op.get_id()
                    Service.profissional_excluir(id)
                    st.success("Profissional excluído com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

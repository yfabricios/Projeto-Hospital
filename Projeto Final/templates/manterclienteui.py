import streamlit as st
import pandas as pd
import time
from service import Service

class ManterClienteUI:
    def main():
        st.header(":red[Cadastro de Clientes]")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterClienteUI.listar()
        with tab2: ManterClienteUI.inserir()
        with tab3: ManterClienteUI.atualizar()
        with tab4: ManterClienteUI.excluir()

    def listar():
        clientes = Service.cliente_listar()
        if len(clientes) == 0: st.write("Nenhum cliente cadastrado")
        else:
            list_dic = []
            for obj in clientes: list_dic.append(obj.to_dict())
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def inserir():
        nome = st.text_input("Informe o nome")
        email = st.text_input("Informe o e-mail")
        fone = st.text_input("Informe o fone")
        senha = st.text_input("Informe a senha", type="password")
        foto = st.file_uploader(
            "Adicionar foto do cliente",
            type=["jpg", "jpeg", "png"],
            help="Clique em Procurar arquivos para escolher uma foto JPG ou PNG.",
            key="cliente_foto_inserir",
        )
        if foto:
            st.image(foto, width=150, caption="Pré-visualização da foto")

        if st.button("Inserir", type="primary"):
            try:
                Service.cliente_inserir(nome, email, fone, senha, foto.getvalue() if foto else None)
                st.success("Cliente inserido com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)

    def atualizar():
        clientes = Service.cliente_listar()
        if len(clientes) == 0: st.write("Nenhum cliente cadastrado")
        else:
            op = st.selectbox("Atualização de Clientes", clientes)
            nome = st.text_input("Novo nome", op.get_nome())
            email = st.text_input("Novo e-mail", op.get_email())
            fone = st.text_input("Novo fone", op.get_fone())
            senha = st.text_input("Nova senha", op.get_senha(), type="password")

            if op.get_foto():
                st.image(op.get_foto(), width=150, caption="Foto atual")
            foto = st.file_uploader(
                "Escolher nova foto (opcional)",
                type=["jpg", "jpeg", "png"],
                help="Clique em Procurar arquivos para substituir a foto atual.",
                key=f"cliente_foto_atualizar_{op.get_id()}",
            )
            if foto:
                st.image(foto, width=150, caption="Pré-visualização da nova foto")

            if st.button("Atualizar", type="primary"):
                try:
                    id = op.get_id()
                    Service.cliente_atualizar(
                        id, nome, email, fone, senha,
                        foto.getvalue() if foto else None,
                    )
                    st.success("Cliente atualizado com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

    def excluir():
        clientes = Service.cliente_listar()
        if len(clientes) == 0: st.write("Nenhum cliente cadastrado")
        else:
            st.warning(
                "Excluir o cliente também apaga seus horários e atendimentos "
                "vinculados, inclusive pagamentos registrados."
            )
            op = st.selectbox("Exclusão de Clientes", clientes)
            if st.button("Excluir", type="primary"):
                try:
                    id = op.get_id()
                    Service.cliente_excluir(id)
                    st.success("Cliente excluído com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
import streamlit as st
import pandas as pd
import time
from service import Service

class ManterServicoUI:
    def main():
        st.header(":red[Cadastro de serviços]")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterServicoUI.listar()
        with tab2: ManterServicoUI.inserir()
        with tab3: ManterServicoUI.atualizar()
        with tab4: ManterServicoUI.excluir()

    def listar():
        servicos = Service.servico_listar()
        if len(servicos) == 0: st.info("Ainda não há serviços cadastrados.")
        else:
            list_dic = []
            for obj in servicos:
                profissional = Service.profissional_listar_id(obj.get_id_profissional())
                list_dic.append({
                    "Código": obj.get_id(),
                    "Serviço": obj.get_descricao(),
                    "Valor (R$)": obj.get_valor(),
                    "Profissional responsável": profissional.get_nome() if profissional else "Não informado",
                })
            df = pd.DataFrame(list_dic)
            st.dataframe(df)

    def inserir():
        profissionais = Service.profissional_listar()
        if not profissionais:
            st.info("Cadastre um profissional antes de adicionar um serviço.")
            return

        st.caption("Escolha o profissional responsável. Os serviços disponíveis dependem da especialidade dele.")
        profissional = st.selectbox(
            "Profissional responsável",
            profissionais,
            index=None,
            key="servico_profissional_inserir",
        )
        valor = st.number_input(
            "Valor do serviço (R$)",
            min_value=0.0,
            step=0.01,
            format="%.2f",
        )
        servicos_disponiveis = Service.servicos_por_especialidade.get(profissional.get_especialidade(), ()) if profissional is not None else ()
        descr = st.selectbox(
            "Tipo de serviço",
            servicos_disponiveis,
            index=None,
            key="servico_descricao_inserir",
        )

        if st.button("Inserir"):
            try:
                if profissional is None:
                    raise ValueError("Escolha o profissional responsável pelo serviço.")
                if descr is None:
                    raise ValueError("Escolha o tipo de serviço que deseja cadastrar.")
                Service.servico_inserir(descr, valor, profissional.get_id())
                st.success("Serviço cadastrado com sucesso.")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)

    def atualizar():
        servicos = Service.servico_listar()
        if len(servicos) == 0: st.info("Ainda não há serviços para editar.")
        else:
            profissionais = Service.profissional_listar()
            if not profissionais:
                st.info("Cadastre um profissional antes de editar um serviço.")
                return

            op = st.selectbox("Serviço que deseja editar", servicos)
            valor = st.number_input(
                "Valor do serviço (R$)",
                min_value=0.0,
                value=float(op.get_valor()),
                step=0.01,
                format="%.2f",
            )

            index_profissional = next((i for i, p in enumerate(profissionais) if p.get_id() == op.get_id_profissional()), None)
            profissional = st.selectbox(
                "Profissional responsável",
                profissionais,
                index=index_profissional,
                key="servico_profissional_atualizar",
            )

            servicos_disponiveis = Service.servicos_por_especialidade.get(profissional.get_especialidade(), ()) if profissional is not None else ()
            index_descricao = servicos_disponiveis.index(op.get_descricao()) if op.get_descricao() in servicos_disponiveis else None
            descr = st.selectbox(
                "Tipo de serviço",
                servicos_disponiveis,
                index=index_descricao,
                key="servico_descricao_atualizar",
            )

            if st.button("Atualizar"):
                try:
                    if profissional is None:
                        raise ValueError("Escolha o profissional responsável pelo serviço.")
                    if descr is None:
                        raise ValueError("Escolha o tipo de serviço.")
                    id = op.get_id()
                    Service.servico_atualizar(id, descr, valor, profissional.get_id())
                    st.success("Alterações salvas com sucesso.")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

    def excluir():
        servicos = Service.servico_listar()
        if len(servicos) == 0: st.info("Ainda não há serviços para excluir.")
        else:
            op = st.selectbox("Serviço que deseja excluir", servicos)
            if st.button("Excluir"):
                try:
                    id = op.get_id()
                    Service.servico_excluir(id)
                    st.success("Serviço excluído com sucesso.")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
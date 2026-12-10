import streamlit as st
import pandas as pd
from service import Service
import time
from datetime import datetime

class ManterAtendimentoUI:
    def main():
        st.header(":red[Cadastro de Atendimentos]")
        tab1, tab2, tab3, tab4 = st.tabs(["Listar", "Inserir", "Atualizar", "Excluir"])
        with tab1: ManterAtendimentoUI.listar()
        with tab2: ManterAtendimentoUI.inserir()
        with tab3: ManterAtendimentoUI.atualizar()
        with tab4: ManterAtendimentoUI.excluir()

    def listar():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: 
            st.write("Nenhum atendimento cadastrado")
        else:
            dic = []
            for obj in atendimentos:
                horario = Service.horario_listar_id(obj.get_id_horario())
                nome_cliente = "Sem cliente"
                if horario is not None:
                    cliente = Service.cliente_listar_id(horario.get_id_cliente())
                    if cliente is not None:
                        nome_cliente = cliente.get_nome()
                else:
                    nome_cliente = "Horário não encontrado"
                dic.append({"id": obj.get_id(), "data": obj.get_data(), "queixa principal": obj.get_queixa_principal(), "cliente": nome_cliente})
            df = pd.DataFrame(dic)
            st.dataframe(df)

    def inserir():
        horarios = Service.horario_listar()
        data = st.text_input("Informe a data e horário do atendimento", datetime.now().strftime("%d/%m/%Y %H:%M"))
        queixa_principal = st.text_input("Informe a queixa principal")
        historico_saude = st.text_input("Informe o histórico de saúde")
        avaliacao = st.text_input("Informe a avaliação")
        prescricao = st.text_input("Informe a prescrição")
        
        horario = st.selectbox("Informe o horário", horarios)
        
        sugestao_valor = 0.0
        if horario and horario.get_id_servico():
            servico = Service.servico_listar_id(horario.get_id_servico())
            if servico:
                sugestao_valor = servico.get_valor()

        total = st.number_input("Valor Total do Atendimento", value=float(sugestao_valor), format="%.2f")
        pago = st.checkbox("Pago?")

        if st.button("Inserir", type="primary"):
            if horario is None:
                st.error("Selecione um horário válido.")
            else:
                Service.atendimento_inserir(
                    datetime.strptime(data, "%d/%m/%Y %H:%M"), 
                    queixa_principal,
                    historico_saude, 
                    avaliacao, 
                    prescricao, 
                    horario.get_id(), 
                    total,
                    pago
                )
                st.success("Atendimento inserido com sucesso")
                time.sleep(2)
                st.rerun()

    def atualizar():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: 
            st.write("Nenhum atendimento cadastrado")
        else:
            horarios = Service.horario_listar()
            op = st.selectbox("Atualização de Atendimentos", atendimentos)
            data = st.text_input("Informe a nova data e horário do atendimento", op.get_data().strftime("%d/%m/%Y %H:%M"))
            queixa_principal = st.text_input("Informe a nova queixa principal", op.get_queixa_principal())
            historico_saude = st.text_input("Informe o novo histórico de saúde", op.get_historico_saude())
            avaliacao = st.text_input("Informe a nova avaliação", op.get_avaliacao())
            prescricao = st.text_input("Informe a nova prescrição", op.get_prescricao())
            
            index_horario = next((i for i, c in enumerate(horarios) if c.get_id() == op.get_id_horario()), None)
            horario = st.selectbox("Informe o novo horário", horarios, index=index_horario)
            
            if st.button("Atualizar", type="primary"):
                if horario is None:
                    st.error("Selecione um horário válido.")
                else:
                    Service.atendimento_atualizar(
                        op.get_id(), 
                        datetime.strptime(data, "%d/%m/%Y %H:%M"), 
                        queixa_principal, 
                        historico_saude, 
                        avaliacao, 
                        prescricao, 
                        horario.get_id(),
                        op.get_total(),
                        op.get_pago(),
                    )
                    st.success("Atendimento atualizado com sucesso")
                    time.sleep(2)
                    st.rerun()

    def excluir():
        atendimentos = Service.atendimento_listar()
        if len(atendimentos) == 0: 
            st.write("Nenhum atendimento cadastrado")
        else:
            op = st.selectbox("Exclusão de Atendimentos", atendimentos)
            if st.button("Excluir", type="primary"):
                Service.atendimento_excluir(op.get_id())
                st.success("Atendimento excluído com sucesso")
                time.sleep(2)
                st.rerun()
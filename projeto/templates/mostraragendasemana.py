import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from service import Service


class MostrarAgendaSemanaUI:
    def main():
        st.header(":red[Agenda dos próximos sete dias]")

        hoje = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        limite = hoje + timedelta(days=7)
        horarios = [
            horario
            for horario in Service.horario_listar()
            if horario.get_data() >= hoje
            and horario.get_data() < limite
            and horario.get_id_cliente() not in (None, 0)
        ]
        horarios.sort(key=lambda horario: horario.get_data())

        if len(horarios) == 0:
            st.write("Nenhum horário agendado nos próximos sete dias")
            return

        clientes = {
            cliente.get_id(): cliente.get_nome()
            for cliente in Service.cliente_listar()
        }
        servicos = {
            servico.get_id(): servico.get_descricao()
            for servico in Service.servico_listar()
        }
        profissionais = {
            profissional.get_id(): profissional.get_nome()
            for profissional in Service.profissional_listar()
        }

        list_dic = []
        for horario in horarios:
            list_dic.append(
                {
                    "id": horario.get_id(),
                    "data e hora": horario.get_data().strftime("%d/%m/%Y %H:%M"),
                    "cliente": clientes.get(horario.get_id_cliente(), "Não encontrado"),
                    "serviço": servicos.get(horario.get_id_servico(), "Não encontrado"),
                    "profissional": profissionais.get(
                        horario.get_id_profissional(), "Não encontrado"
                    ),
                }
            )

        df = pd.DataFrame(
            list_dic,
            columns=["id", "data e hora", "cliente", "serviço", "profissional"],
        )
        st.dataframe(df)

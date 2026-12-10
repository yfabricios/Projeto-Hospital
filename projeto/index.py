from templates.manterclienteui import ManterClienteUI
from templates.manterservicoui import ManterServicoUI
from templates.manterhorarioui import ManterHorarioUI
from templates.mostraragendasemana import MostrarAgendaSemanaUI
from templates.manterprofissionalui import ManterProfissionalUI
from templates.manteratendimentoui import ManterAtendimentoUI
from templates.abrircontaui import AbrirContaUI
from templates.loginui import LoginUI
from templates.perfilclienteui import PerfilClienteUI
from templates.perfilprofissionalui import PerfilProfissionalUI
from templates.visualizarperfil import VisualizarPerfilUI
from templates.agendarservicoui import AgendarServicoUI
from templates.abriragendaui import AbrirAgendaUI
from templates.visualizaragendaui import VisualizarAgendaUI
from templates.visualizarservicosui import VisualizarServicosUI
from templates.confirmarservicoui import ConfirmarServicoUI
from templates.admalterarsenhaui import ADMAlterarSenhaUI
from templates.registraratendimentoui import RegistrarAtendimentoUI
from templates.pagaratendimentoui import PagarAtendimentoUI
from templates.totalizaratendimentoui import TotalizarAtendimentoUI
from templates.totalizarprofissionalui import TotalizarProfissionalUI
from service import Service
import streamlit as st

class IndexUI:
    def menu_admin():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Cadastro de Clientes",
                "Cadastro de Serviços",
                "Cadastro de Horários",
                "Mostrar agenda da semana",
                "Cadastro de Profissionais",
                "Cadastro de Atendimentos",
                "Visualizar perfil",
                "Totalizar atendimentos",
                "Totalizar profissional",
                "Alterar senha",
            ],
        )
        if op == "Cadastro de Clientes": ManterClienteUI.main()
        if op == "Cadastro de Serviços": ManterServicoUI.main()
        if op == "Cadastro de Horários": ManterHorarioUI.main()
        if op == "Mostrar agenda da semana": MostrarAgendaSemanaUI.main()
        if op == "Cadastro de Profissionais": ManterProfissionalUI.main()
        if op == "Cadastro de Atendimentos": ManterAtendimentoUI.main()
        if op == "Visualizar perfil": VisualizarPerfilUI.main()
        if op == "Totalizar atendimentos": TotalizarAtendimentoUI.main()
        if op == "Totalizar profissional": TotalizarProfissionalUI.main()
        if op == "Alterar senha": ADMAlterarSenhaUI.main()
    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin = st.session_state["usuario_nome"] == "admin"
            st.sidebar.write("Bem-vindo(a), " + st.session_state["usuario_nome"])
            if admin: IndexUI.menu_admin()
            else: 
                if st.session_state["usuario_tipo"] == "cliente": IndexUI.menu_cliente()
                elif st.session_state["usuario_tipo"] == "profissional": IndexUI.menu_profissional()
            IndexUI.sair_do_sistema()
    def main():
        Service.cliente_criar_admin()
        IndexUI.sidebar()
    def menu_visitante():
        if "menu_visitante_op" not in st.session_state:
            st.session_state["menu_visitante_op"] = "Entrar"

        with st.sidebar:
            st.title(':red[Bem-Vindo, Visitante!]')
            st.write('---')

            if st.button("Entrar", use_container_width=True): st.session_state["menu_visitante_op"] = "Entrar"
            if st.button("Cadastrar-se", use_container_width=True): st.session_state["menu_visitante_op"] = "Criar Nova Conta"
        if st.session_state["menu_visitante_op"] == "Entrar": LoginUI.main()
        if st.session_state["menu_visitante_op"] == "Criar Nova Conta": AbrirContaUI.main()
    def menu_cliente():
        op = st.sidebar.selectbox("Menu", ["Meus Dados", "Meu Perfil", "Agendar Serviço", "Meus Serviços", "Pagar Atendimento"])
        if op == "Meus Dados": PerfilClienteUI.cliente_main()
        if op == "Meu Perfil": VisualizarPerfilUI.main()
        if op == "Agendar Serviço": AgendarServicoUI.main()
        if op == "Meus Serviços": VisualizarServicosUI.main()
        if op == "Pagar Atendimento": PagarAtendimentoUI.main()
    def menu_profissional():
        op = st.sidebar.selectbox("Menu", ["Meus Dados", "Meu Perfil", "Abrir Agenda", "Minha Agenda", "Confirmar Serviço", "Registrar Atendimento", "Totalizar meus atendimentos"])
        if op == "Meus Dados": PerfilProfissionalUI.profissional_main()
        if op == "Meu Perfil": VisualizarPerfilUI.main()
        if op == "Abrir Agenda": AbrirAgendaUI.main()
        if op == "Minha Agenda": VisualizarAgendaUI.main()
        if op == "Confirmar Serviço": ConfirmarServicoUI.main()
        if op == "Registrar Atendimento": RegistrarAtendimentoUI.main()
        if op == "Totalizar meus atendimentos": TotalizarAtendimentoUI.main()
    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_id"]
            del st.session_state["usuario_nome"]
            st.rerun()

IndexUI.main()
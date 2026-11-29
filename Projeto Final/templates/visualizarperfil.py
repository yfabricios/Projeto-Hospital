import streamlit as st

from service import Service


class VisualizarPerfilUI:
    @staticmethod
    def main():
        st.header("Visualizar perfil")
        eh_admin = st.session_state.get("usuario_nome") == "admin"

        if eh_admin:
            tipo = st.selectbox(
                "Tipo de usuário",
                ["Cliente", "Profissional"],
                key="visualizar_perfil_tipo",
            )
            if tipo == "Cliente":
                usuarios = Service.cliente_listar()
            else:
                usuarios = Service.profissional_listar()

            if not usuarios:
                st.info(f"Nenhum {tipo.lower()} cadastrado.")
                return

            usuario = st.selectbox(
                "Selecione o usuário",
                usuarios,
                format_func=lambda obj: f"{obj.get_nome()} ({obj.get_email()})",
                key=f"visualizar_perfil_{tipo.lower()}",
            )
            VisualizarPerfilUI.exibir(
                usuario,
                tipo.lower(),
                pode_alterar_foto=(
                    tipo.lower() == st.session_state.get("usuario_tipo")
                    and usuario.get_id() == st.session_state.get("usuario_id")
                ),
            )
            return

        tipo = st.session_state.get("usuario_tipo")
        usuario_id = st.session_state.get("usuario_id")
        if tipo == "cliente":
            usuario = Service.cliente_listar_id(usuario_id)
        elif tipo == "profissional":
            usuario = Service.profissional_listar_id(usuario_id)
        else:
            st.error("Não foi possível identificar o perfil do usuário.")
            return

        if usuario is None:
            st.error("O perfil do usuário não foi encontrado.")
            return

        VisualizarPerfilUI.exibir(usuario, tipo, pode_alterar_foto=True)

    @staticmethod
    def exibir(usuario, tipo, pode_alterar_foto):
        st.subheader(usuario.get_nome())
        st.write(f"E-mail: {usuario.get_email()}")
        if tipo == "cliente":
            st.write(f"Telefone: {usuario.get_fone()}")
        else:
            st.write(f"Especialidade: {usuario.get_especialidade()}")

        foto = usuario.get_foto()
        if foto:
            st.image(foto, width=220, caption=f"Foto de perfil de {usuario.get_nome()}")
        else:
            st.info("Este usuário ainda não adicionou uma foto de perfil.")

        if not pode_alterar_foto:
            return

        nova_foto = st.file_uploader(
            "Alterar foto de perfil",
            type=["jpg", "jpeg", "png"],
            help="Selecione uma imagem JPG ou PNG para atualizar sua foto.",
            key=f"visualizar_perfil_foto_{tipo}_{usuario.get_id()}",
        )
        if nova_foto:
            st.image(nova_foto, width=220, caption="Pré-visualização")
            if st.button("Salvar foto de perfil", type="primary"):
                try:
                    if tipo == "cliente":
                        Service.cliente_atualizar(
                            usuario.get_id(),
                            usuario.get_nome(),
                            usuario.get_email(),
                            usuario.get_fone(),
                            usuario.get_senha(),
                            nova_foto.getvalue(),
                        )
                    else:
                        Service.profissional_atualizar(
                            usuario.get_id(),
                            usuario.get_nome(),
                            usuario.get_email(),
                            usuario.get_especialidade(),
                            usuario.get_senha(),
                            nova_foto.getvalue(),
                        )
                    st.success("Foto de perfil atualizada.")
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
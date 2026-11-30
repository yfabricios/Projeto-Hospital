import streamlit as st
from service import Service

class VisualizarPerfilUI:
    def main():
        st.header(":red[Visualizar perfil]")
        if st.session_state["usuario_nome"] == "admin":
            tipo = st.selectbox("Tipo de usuário", ["Cliente", "Profissional"])
            if tipo == "Cliente": usuarios = Service.cliente_listar()
            else: usuarios = Service.profissional_listar()

            if len(usuarios) == 0:
                st.write(f"Nenhum {tipo.lower()} cadastrado")
            else:
                usuario = st.selectbox(
                    "Selecione o usuário",
                    usuarios,
                    format_func=lambda obj: f"{obj.get_nome()} ({obj.get_email()})",
                )
                VisualizarPerfilUI.exibir(usuario, tipo.lower(), False)
        else:
            tipo = st.session_state["usuario_tipo"]
            id = st.session_state["usuario_id"]
            if tipo == "cliente": usuario = Service.cliente_listar_id(id)
            else: usuario = Service.profissional_listar_id(id)

            if usuario is None:
                st.error("O perfil do usuário não foi encontrado.")
            else:
                VisualizarPerfilUI.exibir(usuario, tipo, True)

    def exibir(usuario, tipo, pode_alterar_foto):
        st.subheader(usuario.get_nome())
        st.write(f"E-mail: {usuario.get_email()}")
        if tipo == "cliente":
            st.write(f"Telefone: {usuario.get_fone()}")
        else:
            st.write(f"Especialidade: {usuario.get_especialidade()}")

        if usuario.get_foto():
            st.image(usuario.get_foto(), width=220, caption="Foto de perfil")
        else: st.write("Este usuário ainda não adicionou uma foto de perfil.")

        if not pode_alterar_foto:
            return

        foto = st.file_uploader(
            "Alterar foto de perfil",
            type=["jpg", "jpeg", "png"],
            help="Selecione uma imagem JPG ou PNG para atualizar sua foto.",
            key=f"visualizar_perfil_foto_{tipo}_{usuario.get_id()}",
        )
        if foto:
            st.image(foto, width=220, caption="Pré-visualização")
            if st.button("Salvar foto de perfil"):
                try:
                    if tipo == "cliente":
                        Service.cliente_atualizar(
                            usuario.get_id(),
                            usuario.get_nome(),
                            usuario.get_email(),
                            usuario.get_fone(),
                            usuario.get_senha(),
                            foto.getvalue(),
                        )
                    else:
                        Service.profissional_atualizar(
                            usuario.get_id(),
                            usuario.get_nome(),
                            usuario.get_email(),
                            usuario.get_especialidade(),
                            usuario.get_senha(),
                            foto.getvalue(),
                        )
                    st.success("Foto de perfil atualizada")
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)

from multiprocessing.sharedctypes import Value
from models.cliente import Cliente
from dao_sql.clientedao import ClienteDAO
from models.servico import Servico
from dao_sql.servicodao import ServicoDAO
from models.horario import Horario
from dao_sql.horariodao import HorarioDAO
from models.profissional import Profissional
from dao_sql.profissionaldao import ProfissionalDAO
from models.atendimento import Atendimento
from dao_sql.atendimentodao import AtendimentoDAO
from datetime import datetime, timedelta

class Service:
    SERVICOS_POR_ESPECIALIDADE = {
        "Cardiologista": (
            "Consulta cardiológica",
            "Eletrocardiograma",
            "Avaliação cardiovascular",
        ),
        "Psiquiatra": (
            "Consulta psiquiátrica",
            "Acompanhamento psiquiátrico",
            "Avaliação psiquiátrica",
        ),
        "Dentista": (
            "Consulta odontológica",
            "Limpeza dentária",
            "Restauração dentária",
        ),
        "Dermatologista": (
            "Consulta dermatológica",
            "Exame dermatológico",
            "Dermatoscopia",
        ),
        "Oftalmologista": (
            "Consulta oftalmológica",
            "Exame de acuidade visual",
            "Mapeamento de retina",
        ),
    }

    @staticmethod
    def _validar_especialidade(especialidade):
        if especialidade not in Service.SERVICOS_POR_ESPECIALIDADE:
            raise ValueError("Selecione uma especialidade válida")

    @staticmethod
    def _validar_servico_especialidade(descricao, especialidade):
        Service._validar_especialidade(especialidade)
        if descricao not in Service.SERVICOS_POR_ESPECIALIDADE[especialidade]:
            raise ValueError(
                "O serviço selecionado não corresponde à especialidade do profissional"
            )

    @staticmethod
    def cliente_inserir(nome, email, fone, senha, foto=None):
        if email == "admin": raise ValueError('E-mail reservado para o admin')

        for obj in Service.cliente_listar():
            if obj.get_email() == email: raise ValueError("E-mail já cadastrado em outro cliente")

        for obj in Service.profissional_listar():
            if obj.get_email() == email: raise ValueError("E-mail já cadastrado em um profissonal")

        obj = Cliente(0, nome, email, fone, senha, foto)
        ClienteDAO().inserir(obj)

    @staticmethod
    def cliente_listar():
        r = ClienteDAO().listar()
        r.sort(key = lambda obj : obj.get_nome().casefold())
        return r
    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)
    
    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha, foto=None):
        if email == "admin": raise ValueError('E-mail reservado para o admin')

        for obj in Service.cliente_listar():
            if obj.get_id() != id and obj.get_email() == email: raise ValueError("E-mail já cadastrado em outro cliente")

        for obj in Service.profissional_listar():
            if obj.get_email() == email: raise ValueError("E-mail já cadastrado em um profissonal")

        atual = Service.cliente_listar_id(id)
        if foto is None and atual is not None:
            foto = atual.get_foto()
        obj = Cliente(id, nome, email, fone, senha, foto)
        ClienteDAO().atualizar(obj)

    @staticmethod
    def cliente_excluir(id):
        ClienteDAO().excluir(id)

    @staticmethod
    def cliente_visualizar_servicos(id_cliente):
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_cliente() == id_cliente: h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h
    
    @staticmethod
    def servico_inserir(descricao, valor, id_profissional):
        profissional = Service.profissional_listar_id(id_profissional)
        if profissional is None:
            raise ValueError("Selecione um profissional válido para o serviço")
        Service._validar_servico_especialidade(descricao, profissional.get_especialidade())
        for obj in Service.servico_listar():
            if (obj.get_id_profissional() == id_profissional and obj.get_descricao() == descricao):
                raise ValueError("Serviço já cadastrado")
        c = Servico(0, descricao, valor, id_profissional)
        ServicoDAO().inserir(c)

    @staticmethod
    def servico_listar():
        r = ServicoDAO().listar()
        r.sort(key = lambda obj : obj.get_descricao().casefold())
        return r
    @staticmethod
    def servico_listar_id(id):
        return ServicoDAO().listar_id(id)

    @staticmethod
    def servico_listar_profissional(id_profissional):
        return [
            servico
            for servico in Service.servico_listar()
            if servico.get_id_profissional() == id_profissional
        ]

    @staticmethod
    def servico_atualizar(id, descricao, valor, id_profissional):
        servico_atual = Service.servico_listar_id(id)
        if servico_atual is None:
            raise ValueError("Serviço não encontrado")
        profissional = Service.profissional_listar_id(id_profissional)
        if profissional is None:
            raise ValueError("Selecione um profissional válido para o serviço")
        Service._validar_servico_especialidade(descricao, profissional.get_especialidade())
        for obj in Service.servico_listar():
            if (obj.get_id() != id and obj.get_id_profissional() == id_profissional and obj.get_descricao() == descricao):
                raise ValueError("Descrição já cadastrada em outro serviço")
        if servico_atual.get_id_profissional() != id_profissional:
            horarios_do_servico = [
                horario
                for horario in Service.horario_listar()
                if horario.get_id_servico() == id
            ]
            for horario in horarios_do_servico:
                if horario.get_id_profissional() != id_profissional: raise ValueError("O serviço possui horários vinculados a outro profissional")
        c = Servico(id, descricao, valor, id_profissional)
        ServicoDAO().atualizar(c)

    @staticmethod
    def servico_excluir(id):
        for obj in Service.horario_listar():
            if obj.get_id_servico() == id:
                raise ValueError("Serviço já agendado: não é possível excluir")

        ServicoDAO().excluir(id)

    @staticmethod
    def horario_inserir(data, confirmado, id_cliente, id_servico, id_profissional):
        Service._validar_servico_profissional(id_servico, id_profissional)
        for obj in Service.horario_listar():
            if obj.get_id_profissional() == id_profissional and obj.get_data() == data:
                raise ValueError("O profissional já possui um horário cadastrado nessa mesma data e hora")

        obj = Horario(0, data)
        obj.set_confirmado(confirmado)
        obj.set_id_cliente(id_cliente)
        obj.set_id_servico(id_servico)
        obj.set_id_profissional(id_profissional)
        HorarioDAO().inserir(obj)

    @staticmethod
    def horario_listar():
        r = HorarioDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r
    
    @staticmethod
    def horario_listar_id(id):
        return HorarioDAO().listar_id(id)
    
    @staticmethod
    def horario_atualizar(id, data, confirmado, id_cliente, id_servico, id_profissional):
        Service._validar_servico_profissional(id_servico, id_profissional)
        for obj in Service.horario_listar():
            if obj.get_id() != id and obj.get_id_profissional() == id_profissional and obj.get_data() == data:
                raise ValueError("O profissional já possui outro horário cadastrado nessa mesma data e hora")
            
        obj = Horario(id, data)
        obj.set_confirmado(confirmado)
        obj.set_id_cliente(id_cliente)
        obj.set_id_servico(id_servico)
        obj.set_id_profissional(id_profissional)
        HorarioDAO().atualizar(obj)

    @staticmethod
    def _validar_servico_profissional(id_servico, id_profissional):
        if id_servico is None:
            return
        servico = Service.servico_listar_id(id_servico)
        if servico is None: raise ValueError("O serviço selecionado não foi encontrado")
        if servico.get_id_profissional() != id_profissional: raise ValueError("O serviço selecionado não está vinculado a esse profissional")
        profissional = Service.profissional_listar_id(id_profissional)
        if profissional is None: raise ValueError("O profissional selecionado não foi encontrado")
        Service._validar_servico_especialidade(servico.get_descricao(), profissional.get_especialidade())

    @staticmethod
    def horario_excluir(id):
        HorarioDAO().excluir(id)

    @staticmethod
    def horario_listar_disponiveis(id_profissional):
        r = []
        agora = datetime.now()
        for h in Service.horario_listar():
            if h.get_data() >= agora and h.get_confirmado() == False and h.get_id_cliente() == None and h.get_id_profissional() == id_profissional: r.append(h)
        r.sort(key = lambda h : h.get_data())
        return r

    @staticmethod
    def abrir_agenda(data, horario_inicial, horario_final, intervalo, id_profissional):
        h_inicio, m_inicio = map(int, horario_inicial.split(":"))
        h_final, m_final = map(int, horario_final.split(":"))
        inicial = timedelta(hours=h_inicio, minutes=m_inicio)
        final = timedelta(hours=h_final, minutes=m_final)
        inter = timedelta(minutes=int(intervalo))
        data = datetime.strptime(data, "%d/%m/%Y")
        while inicial <= final:
            data_datetime = data + inicial
            Service.horario_inserir(data_datetime, False, None, None, id_profissional)
            inicial += inter

    @staticmethod
    def profissional_inserir(nome, email, especialidade, senha, foto=None):
        Service._validar_especialidade(especialidade)
        if email == "admin": raise ValueError('E-mail reservado para o admin')

        for obj in Service.cliente_listar():
            if obj.get_email() == email: raise ValueError("E-mail já cadastrado em um cliente")

        for obj in Service.profissional_listar():
            if obj.get_email() == email: raise ValueError("E-mail já cadastrado em outro profissional")
            
        obj = Profissional(0, nome, email, especialidade, senha, foto)
        ProfissionalDAO().inserir(obj)

    @staticmethod
    def profissional_listar():
        r = ProfissionalDAO().listar()
        r.sort(key = lambda obj : obj.get_especialidade() + obj.get_nome())
        return r
    @staticmethod
    def profissional_listar_id(id):
        return ProfissionalDAO().listar_id(id)
    @staticmethod
    def profissional_atualizar(id, nome, email, especialidade, senha, foto=None):
        Service._validar_especialidade(especialidade)
        if email == "admin": raise ValueError('E-mail reservado para o admin')

        for obj in Service.cliente_listar():
            if obj.get_email() == email: raise ValueError("E-mail já cadastrado em um cliente")

        for obj in Service.profissional_listar():
            if obj.get_id() != id and obj.get_email() == email: raise ValueError("E-mail já cadastrado em outro profissional")
            
        atual = Service.profissional_listar_id(id)
        if atual is not None and atual.get_especialidade() != especialidade:
            for servico in Service.servico_listar_profissional(id):
                Service._validar_servico_especialidade(servico.get_descricao(), especialidade)
        if foto is None and atual is not None:
            foto = atual.get_foto()
        obj = Profissional(id, nome, email, especialidade, senha, foto)
        ProfissionalDAO().atualizar(obj)

    @staticmethod
    def profissional_excluir(id):
        for obj in Service.horario_listar():
            if obj.get_id_profissional() == id:
                raise ValueError("Profissional possui horário cadastrado: não é possível excluir")
        for obj in Service.servico_listar_profissional(id):
            raise ValueError("Profissional possui serviços cadastrados: não é possível excluir")
        ProfissionalDAO().excluir(id)
    
    @staticmethod
    def profissional_visualizar_agenda(id_profissional):
        h = []
        horarios = Service.horario_listar()
        for obj in horarios:
            if obj.get_id_profissional() == id_profissional: h.append(obj)
        h.sort(key = lambda obj : obj.get_data())
        return h

    @staticmethod
    def atendimento_inserir(data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago):
        obj = Atendimento(0, data, queixa_principal, historico_saude, avaliacao, prescricao)
        obj.set_id_horario(id_horario)
        obj.set_total(total)
        obj.set_pago(pago)
        AtendimentoDAO().inserir(obj)

    @staticmethod
    def atendimento_listar():
        r = AtendimentoDAO().listar()
        r.sort(key = lambda obj : obj.get_data())
        return r

    @staticmethod
    def atendimento_listar_id(id):
        return AtendimentoDAO().listar_id(id)

    @staticmethod
    def profissional_totalizar_atendimentos(id_profissional, data_inicial, data_final):
        if data_inicial > data_final:
            raise ValueError("A data inicial não pode ser posterior à data final")

        servicos = Service.servico_listar_profissional(id_profissional)
        totais = {servico.get_id(): 0 for servico in servicos}
        horarios = {
            horario.get_id(): horario
            for horario in Service.horario_listar()
            if horario.get_id_profissional() == id_profissional
        }
        for atendimento in Service.atendimento_listar():
            if not data_inicial <= atendimento.get_data().date() <= data_final:
                continue
            horario = horarios.get(atendimento.get_id_horario())
            if horario and horario.get_id_servico() in totais:
                totais[horario.get_id_servico()] += 1

        return [
            {
                "Serviço": servico.get_descricao(),
                "Quantidade de atendimentos": totais[servico.get_id()],
            }
            for servico in servicos
        ]

    @staticmethod
    def profissional_totalizar_atendimentos_periodo(data_inicial, data_final):
        if data_inicial > data_final:
            raise ValueError("A data inicial não pode ser posterior à data final")

        profissionais = Service.profissional_listar()
        totais = {
            profissional.get_id(): 0
            for profissional in profissionais
        }
        horarios = {
            horario.get_id(): horario
            for horario in Service.horario_listar()
        }

        for atendimento in Service.atendimento_listar():
            if not data_inicial <= atendimento.get_data().date() <= data_final:
                continue
            horario = horarios.get(atendimento.get_id_horario())
            if horario and horario.get_id_profissional() in totais:
                totais[horario.get_id_profissional()] += 1

        return [
            {
                "id_profissional": profissional.get_id(),
                "Profissional": profissional.get_nome(),
                "Quantidade de serviços": totais[profissional.get_id()],
            }
            for profissional in profissionais
        ]

    @staticmethod
    def profissional_listar_atendimentos(id_profissional, data_inicial, data_final):
        if data_inicial > data_final:
            raise ValueError("A data inicial não pode ser posterior à data final")

        horarios = {
            horario.get_id(): horario
            for horario in Service.horario_listar()
            if horario.get_id_profissional() == id_profissional
        }
        servicos = {
            servico.get_id(): servico
            for servico in Service.servico_listar()
        }
        clientes = {
            cliente.get_id(): cliente
            for cliente in Service.cliente_listar()
        }
        resultados = []
        for atendimento in Service.atendimento_listar():
            data_atendimento = atendimento.get_data().date()
            if data_inicial <= data_atendimento <= data_final:
                pass

            horario = horarios.get(atendimento.get_id_horario())
            if horario is None:
                continue

            servico = servicos.get(horario.get_id_servico())
            cliente = clientes.get(horario.get_id_cliente())
            resultados.append(
                {
                    "data": atendimento.get_data(),
                    "cliente": cliente.get_nome() if cliente else "Sem cliente",
                    "servico": servico.get_descricao() if servico else "Sem serviço",
                    "valor": atendimento.get_total(),
                    "pago": atendimento.get_pago(),
                    "id_servico": servico.get_id() if servico else None,
                }
            )
        return resultados

    @staticmethod
    def atendimento_atualizar(id, data, queixa_principal, historico_saude, avaliacao, prescricao, id_horario, total, pago):
        obj = Atendimento(id, data, queixa_principal, historico_saude, avaliacao, prescricao)
        obj.set_id_horario(id_horario)
        obj.set_total(total)
        obj.set_pago(pago)
        AtendimentoDAO().atualizar(obj)
    @staticmethod
    def atendimento_excluir(id):
        AtendimentoDAO().excluir(id)

    @staticmethod
    def cliente_criar_admin():
        for c in Service.cliente_listar():
            if c.get_email() == "admin": 
                return
        admin = Cliente(0, "admin", "admin", "fone", "1234")
        ClienteDAO().inserir(admin)

    @staticmethod
    def cliente_autenticar(email, senha):
        for c in Service.cliente_listar():
            if c.get_email() == email and c.get_senha() == senha: return {"id": c.get_id(), "nome": c.get_nome()}
        return None
    
    @staticmethod
    def profissional_autenticar(email, senha):
        for p in Service.profissional_listar():
            if p.get_email() == email and p.get_senha() == senha: return {"id": p.get_id(), "nome": p.get_nome()}
        return None
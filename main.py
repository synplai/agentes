from crewai import Agent, Task, Crew, Process, LLM
from dotenv import load_dotenv
from pathlib import Path
from crewai.tools import tool
import sqlite3

from crewai.knowledge.source.text_file_knowledge_source import(
    TextFileKnowledgeSource
)

arquivos = [
    str(arquivo.relative_to("knowledge"))
    for arquivo in Path("knowledge/conhecimento").glob("*.md")
]

knowledge = TextFileKnowledgeSource(
file_paths = arquivos
)

modelo = LLM(
    model = "openai/gpt-4.1-mini",
    temperature = 0.2
)

@tool
def consultar_cliente(nome: str) -> str:
    """
     Consulta obrigatoriamente o cadastro de um cliente pelo nome da empresa.

    Use esta ferramenta sempre que um chamado mencionar o nome de uma empresa.
    Retorna nome, status do contrato, plano, cidade e segmento.
    O status pode ser Ativo, Suspenso ou Inativo.
    """

    conn = sqlite3.connect("clientes.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT nome, status, plano, cidade, segmento
        FROM clientes
        WHERE nome LIKE ?
    """, (f"%{nome}%",))

    resultado = cursor.fetchone()

    conn.close()

    if not resultado:
        return "Cliente não encontrado."

    return f"""
Nome: {resultado[0]}
Status: {resultado[1]}
Plano: {resultado[2]}
Cidade: {resultado[3]}
Segmento: {resultado[4]}
"""

load_dotenv()

analista = Agent(
    role = "Analista de chamados corporativos",
    goal = "Analisar chamados e identificar prioridade, impacto e possíveis causas",
    backstory = """Você é um analista de suporte sênior especializado em sistemas corporativos, infraestrutura e aplicações B2B.""",
    llm=modelo,
    knowledge_sources = [knowledge],
    verbose = True
)

especialista_tecnico = Agent(
    role = "Especialista técnico de aplicações corporativas",
    goal = "Investigar tecnicamente possíveis causas de falhas e lentidão em sistemas empresariais",
    backstory = "Você é um desenvolvedor sênior com experiência em Python, APIs, PostgreSQL, servidores, observabilidade e aplicações distribuídas",
    knowledge_sources = [knowledge],
    tools = [consultar_cliente],
    verbose = True
)

analista_negocio = Agent(
    role = "Analista de impacto no negócio",
    goal = "Avaliar como incidentes técnicos afetam a operação, os usuários, os clientes e os indicadores da empresa",
    backstory = "Você trabalha com processos empresariais, atendimento B2B, operações e gestão de incidentes.",
    knowledge_sources = [knowledge],
    verbose = True
)

gerente_atendimento = Agent(
    role = "Gerente de atendimento ao cliente",
    goal = "Transformar análises técnicas em uma resposta clara, profissional e transparente para o cliente",
    backstory = "Você é responsável por comunicação de incidentes, relacionamento com clientes empresariais e gestão de expectativas.",
    knowledge_sources = [knowledge],
    verbose = True
)

analisar_chamado = Task(
    description = (
        """
        Analise o chamado abaixo:

        {chamado}

        Identifique:
        1. Categoria do problema;
        2. Prioridade;
        3. Impacto no negócio;
        4. Possíveis causas;
        5. Informações adicionais necessárias;
        6. Próxima ação recomendada.
        """
    ),
    expected_output = (
        """
        um relatório em Markdown com categoria, prioridade, impacto, possíveis causas, perguntas ao cliente e próximos passos.
        """
    ),
    agent = analista
)

triagem = Task(
    description = (
        """
        Faça a triagem do chamado:

        {chamado}

        Classifique o problema, determine a prioridadde e identifique informações que ainda precisam ser coletadas.
        """
    ),
    expected_output = "Relatório estruturado de triagem do chamado.",
    agent = analista
)

diagnostico = Task(
    description = (
        """
        Com base no chamado, na triagem e na consulta cadastral,
        faça uma análise técnica.

        Antes de sugerir falha técnica, considere obrigatoriamente
        o status cadastral retornado pela consulta ao banco.

        Se o cliente estiver Suspenso ou Inativo:
        - destaque esse fato;
        - considere bloqueio contratual ou administrativo como hipótese;
        - não trate o problema imediatamente como falha da aplicação;
        - recomende confirmação com a área responsável pelo contrato.

        Apresente:
        - hipóteses;
        - evidências necessárias;
        - verificações recomendadas;
        - riscos;
        - plano inicial de diagnóstico.

        Não afirme que uma hipótese é verdadeira sem evidências.
        """
    ),
    expected_output = (
        "Diagnóstico técnico preliminar com hipóteses, verificações e plano de investigação."
    ),
    agent = especialista_tecnico,
    context=[triagem]
)

avaliar_impacto = Task(
    description = (
        """
        Avalie o impacto empresarial do incidente.

        Considere:
        - quantidade de usuários afetados;
        - processos interrompidos;
        - risco financeiro;
        - risco operacional;
        - urgência de comunicação.
        """
    ),
    expected_output = "Avaliação objetiva do impacto empresarial",
    agent = analista_negocio,
    context = [triagem, diagnostico]
)

responder_cliente = Task(
    description = (
        """
        Escreva uma resposta profissional para o cliente.

        A resposta deve:
        - nome da empresa
        - reconehcer o problema;
        - explicar o que já foi identificado;
        - não inventar uma causa definitiva;
        - apresentar os próximos passos;
        - evitar linguagem ténica excessiva;
        - não prometer prazo sem evidências.
        - finalizar com seu nome (João da Silva) de forma cordial
        """
    ),
    expected_output = (
        """
        Mensagem pronta para ser enviada ao cliente, seguida por uma lista interna de próximos passos.
        """
    ),
    agent = gerente_atendimento,
    context = [triagem, diagnostico, avaliar_impacto],
    output_file = "resposta.md"
)

equipe = Crew(
    agents = [
        analista,
        especialista_tecnico,
        analista_negocio,
        gerente_atendimento
        ],
    tasks = [
        triagem,
        diagnostico,
        avaliar_impacto,
        responder_cliente
        ],
    process = Process.sequential,
    verbose = True
)

resultado = equipe.kickoff(
    inputs = {
        "chamado":(
            """
            Parece que nosso sistema parou, todos aqui na Delta Mineração estão dizendo que a aplicação não funciona mais.
            """
        )
    }
)
print("\nResultado final\n")
print(resultado.raw)
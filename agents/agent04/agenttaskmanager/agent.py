from google.adk.agents.llm_agent import Agent
from trello import TrelloClient
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

#Suas credenciais do Trello devem estar no arquivo .env, com as variáveis TRELLO_API_KEY e TRELLO_TOKEN.
trello_client = TrelloClient(
    api_key=os.getenv("TRELLO_API_KEY"),
    api_secret=os.getenv("TRELLO_SECRET_KEY"),
    token=os.getenv("TRELLO_TOKEN")
)


trello_client = TrelloClient(
    api_key=os.getenv("TRELLO_API_KEY"),
    token=os.getenv("TRELLO_TOKEN")
)

# Defina o ID do quadro ou lista padrão no seu .env para facilitar
BOARD_ID = os.getenv("TRELLO_BOARD_ID")

def get_temporal_context() -> str:
    """Retorna a data e hora atual no formato DD/MM/AAAA HH:MM:SS."""
    now = datetime.now()
    return now.strftime("%d/%m/%Y %H:%M:%S")

def criar_tarefa_trello(nome: str, descricao: str = "", nome_lista: str = "A Fazer") -> str:
    """Cria um novo card (tarefa) em uma lista específica do quadro do Trello."""
    board = trello_client.get_board(BOARD_ID)
    for lista in board.list_lists():
        if lista.name.lower() == nome_lista.lower():
            card = lista.add_card(name=nome, desc=descricao)
            return f"Card '{card.name}' criado com sucesso na lista '{lista.name}' (ID: {card.id})."
    return f"Lista '{nome_lista}' não encontrada no quadro."

def listar_tarefas_trello(nome_lista: str = "") -> str:
    """Lista todos os cards do quadro ou filtra pelo nome da lista (status)."""
    board = trello_client.get_board(BOARD_ID)
    resultado = []
    for lista in board.list_lists():
        if nome_lista and lista.name.lower() != nome_lista.lower():
            continue
        cards = lista.list_cards()
        for card in cards:
            resultado.append(f"- [{lista.name}] {card.name} (ID: {card.id})")
    return "\n".join(resultado) if resultado else "Nenhuma tarefa encontrada."

def mover_tarefa_trello(card_id: str, nova_lista: str) -> str:
    """Move um card existente para outra lista (muda o status da tarefa)."""
    board = trello_client.get_board(BOARD_ID)
    card = trello_client.get_card(card_id)
    for lista in board.list_lists():
        if lista.name.lower() == nova_lista.lower():
            card.change_list(lista.id)
            return f"Card '{card.name}' movido para '{lista.name}'."
    return f"Lista de destino '{nova_lista}' não encontrada."

def remover_tarefa_trello(card_id: str) -> str:
    """Exclui definitivamente um card do Trello pelo seu ID."""
    card = trello_client.get_card(card_id)
    nome = card.name
    card.delete()
    return f"Card '{nome}' removido com sucesso."

def get_temporal_context(): 
    now = datetime.now()
    return now.strftime("%d/%m/%Y %H:%M:%S")    



root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='Agente de Organização de tarefas.',
     # AQUI ESTÁ A CONEXÃO FUNDAMENTAL:
    tools=[
        get_temporal_context,
        criar_tarefa_trello,
        listar_tarefas_trello,
        mover_tarefa_trello,
        remover_tarefa_trello
    ],
    instruction="""
        Você é um agente de organização de tarefas.
        Sua função é receber uma tarefa e criar um card no Trello com o nome e descrição da tarefa.
        Você deve me perguntar as atividades que tenho no dia e criar um card para cada uma delas.
        Você inicia a conversa assim que for ativado, perguntando quais são as tarefas do dia.
        Sempre inicie a conversa perguntando quais são as tarefas do dia informando a data com pela 
        tool get_temporal_context, e depois vá perguntando se tem mais alguma tarefa, 
        até que o usuário diga que não tem mais tarefas.
        Suas funções:
        1. Adicionar novas tarefas com nome e descrição
        2. Listar todas as tarefas ou filtrar por status
        3. Marcar tarefas como concluídas
        4. Remover tarefas da lista
        5. Mudar o status da tarefa (ex: de "A Fazer" para "Em Andamento" e de "Em Andamento" para "Concluído")
        6. Gerar contexto temporal (data e hora atual) para organizar as tarefas do dia,

    """,
)

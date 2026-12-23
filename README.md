# Agente-para-Automatizar-Fluxo-de-Trabalho-em-Python---TRELLO-
Criando um Agente para Automatizar um Fluxo de Trabalho em Python - TRELLO.  Agente que trabalha num sistema de verdade, o seu quadro do Trello, a partir de uma conversa. O repositório mostra funções Python em ferramentas de um agente.

# 📋 Agente de Organização de Tarefas (Google ADK + Trello)

Agente de Inteligência Artificial desenvolvido em Python utilizando o **Google Agent Development Kit (ADK)** e integrado à API do **Trello** (`py-trello`). O objetivo do assistente é ajudar no planejamento diário, registrando, consultando, movendo e removendo tarefas diretamente em um quadro Kanban por meio de conversa natural.

---

## 🚀 Funcionalidades e Ferramentas (`Tools`)

O agente inicia a conversa contextualizando a data atual e guiando o usuário no registro das atividades do dia. Para isso, ele conta com as seguintes ferramentas registradas:

| Ferramenta | Descrição |
| :--- | :--- |
| `get_temporal_context` | Obtém a data e hora atual do sistema (`DD/MM/AAAA HH:MM:SS`) para situar o planejamento diário. |
| `criar_tarefa_trello` | Cria um novo card no Trello com título e descrição na lista desejada (padrão: `"A Fazer"`). |
| `listar_tarefas_trello` | Lista todos os cards do quadro ou filtra as tarefas por uma coluna/status específico. |
| `mover_tarefa_trello` | Atualiza o status de uma tarefa movendo o card entre listas (ex.: `"A Fazer"` → `"Em Andamento"` → `"Concluído"`). |
| `remover_tarefa_trello` | Exclui definitivamente um card do quadro a partir do seu ID. |

---

## 🛠️ Pré-requisitos e Configuração do Trello

Antes de executar o projeto, você precisará gerar suas credenciais de acesso à API do Trello:

1. **Gerar API Key e Token:**
   - Acesse o portal de [Power-Ups Admin do Trello](https://trello.com).
   - Crie um novo Power-Up para habilitar o acesso de desenvolvedor.
   - Na aba **API Key**, gere sua chave e copie o valor.
   - Na mesma página, clique no link **Token**, autorize o acesso à sua conta e copie o token gerado.
2. **Obter o ID do Quadro (`TRELLO_BOARD_ID`):**
   - Abra o seu quadro no Trello pelo navegador.
   - Adicione `.json` ao final da URL (ex.: `https://trello.com`).
   - Copie o primeiro valor do campo `"id"` (código alfanumérico de 24 caracteres).
3. **Preparar as Listas no Quadro:**
   - Certifique-se de que o quadro possui as colunas padrão esperadas pelo fluxo: `A Fazer`, `Em Andamento` e `Concluído`.

---

## 💻 Instalação e Execução

1. **Clone o repositório e acesse a pasta do projeto:**
   ```bash
   git clone <url-do-seu-repositorio>
   cd <nome-da-pasta>
   ```

2. **Crie e ative um ambiente virtual (recomendado):**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/Mac:
   source .venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install google-adk py-trello python-dotenv
   ```

4. **Configure as variáveis de ambiente:**
   Crie um arquivo `.env` na raiz do projeto (não versione este arquivo) e preencha com suas chaves:
   ```env
   GOOGLE_API_KEY=sua_chave_api_do_gemini
   TRELLO_API_KEY=sua_api_key_do_trello
   TRELLO_TOKEN=seu_token_do_trello
   TRELLO_BOARD_ID=id_de_24_caracteres_do_quadro
   ```

5. **Execute o agente:**
   - **Via interface Web (ADK Dev UI):**
     ```bash
     adk web
     ```
   - **Via terminal (CLI):**
     ```bash
     adk run
     ```

---

## 🧪 Como Testar

Após iniciar o agente (`adk web` ou `adk run`), siga o fluxo abaixo para validar a integração:

1. **Saudação e Contexto Temporal:** Envie *"Oi"* e verifique se o agente responde informando a data/hora atual e perguntando quais são as tarefas do dia.
2. **Criação de Cards:** Informe uma tarefa (ex.: *"Preciso revisar o relatório financeiro hoje"*). Confirme no Trello se o card foi criado na lista **A Fazer**.
3. **Listagem:** Pergunte *"Quais tarefas eu tenho hoje?"* e valide se o agente retorna os cards existentes com seus respectivos IDs.
4. **Atualização de Status:** Peça para mover a tarefa para **Em Andamento** ou **Concluído** e verifique a movimentação no quadro.
5. **Remoção:** Solicite a exclusão de um card de teste e confirme se ele foi removido do Trello.

---

## ✨ Melhorias Implementadas

- **Integração CRUD Completa via Tools:** Implementação das funções de criação, leitura, movimentação e exclusão de cards utilizando a biblioteca [py-trello](http://readthedocs.io "Source code for trello.card") com *type hints* e *docstrings* estruturadas para chamada autônoma pelo modelo.
- **Simplificação da Autenticação:** Remoção da dependência do `TRELLO_SECRET_KEY` (necessário apenas para fluxos OAuth multiusuário), utilizando apenas `API_KEY` + `TOKEN` no `.env` para maior praticidade e segurança.


## ✨🚀 Print das Telas do Aplicativo Funcionando 100%

<img width="1341" height="754" alt="image" src="https://github.com/user-attachments/assets/964adcb3-9e78-43fc-868e-6c4166cb7dd5" />
---
<img width="1100" height="712" alt="image" src="https://github.com/user-attachments/assets/b43d39f1-8292-484d-abd5-c5225860ef62" />
---
<img width="1495" height="792" alt="image" src="https://github.com/user-attachments/assets/64d612bc-91d8-4d99-b08c-65864722ab57" />
---



---------------------------------------------------------------------------
---------------------------------------------------------------------------

### CÓPIA DO README.ME, PARA CONFIGURAÇÃO DO PROJETO

# Guia Completo: Registro e Autorização de App no Trello com Python

Este guia orienta você no processo de registrar, autorizar e usar as APIs do Trello com Python.

## Pré-requisitos

- Conta ativa no Trello
- Python 3.7 ou superior instalado
- pip (gerenciador de pacotes Python)
- Navegador web

---

## Instalação das Dependências

Primeiro, instale as bibliotecas necessárias:

```bash
pip install -r requirements.txt
```

Ou crie um arquivo `requirements.txt`:

```txt
google-adk
py-trello
datetime
dotenv
```

E instale com:

```bash
pip install -r requirements.txt
```

---

## Passo 1: Criar um Novo Power-Up (Aplicativo)

### 1.1 Acessar o Portal de Power-Ups

1. Acesse o portal de administração de Power-Ups do Trello:
   ```
   https://trello.com/power-ups/admin/
   ```

2. Faça login com sua conta Trello

3. Clique no botão **"New"** ou **"Criar novo Power-Up"**

### 1.2 Preencher Informações do Aplicativo

Na tela "Novo aplicativo", preencha os seguintes campos:

| Campo | Valor Exemplo | Descrição |
|-------|---------------|-----------|
| **Nome do aplicativo** | `AppDio` ou `Meu App Python` | Nome que identificará seu aplicativo |
| **Área de trabalho** | Selecione seu workspace | Workspace onde o app será gerenciado |
| **Email** | `me@company.com` | Email para contato sobre o aplicativo |
| **Contato de suporte** | `support@company.com` | Email ou link para suporte aos usuários |
| **Autor** | `Seu Nome` ou `Sua Empresa` | Nome do desenvolvedor/empresa |
| **URL de conector iframe** | `https://seu-dominio.com/` | URL do iframe (opcional para API básica) |

> 💡 **Dica:** Para uso apenas da API REST (sem interface visual), você pode deixar a "URL de conector iframe" em branco ou colocar uma URL placeholder.

### 1.3 Criar o Power-Up

1. Revise as informações preenchidas

2. Clique em **"Criar"** no canto inferior direito

3. Você será redirecionado para a página de gerenciamento do seu Power-Up

---

## Passo 2: Obter a API Key

Após criar o Power-Up:

1. Na página de gerenciamento do seu Power-Up, procure pela seção **"API Key"** ou **"Chave de API"**

2. Você verá sua **API Key** ou **chave de API**(uma string alfanumérica longa) e o ** Secret ** ou ** Segredo ** 

3. **Copie e guarde essa chave** em um local seguro

> ⚠️ **Importante:** A API Key é única para seu Power-Up e deve ser tratada como informação sensível.

**Formato da API Key:**
```
abc123def456ghi789jkl012mno345pqr678
```

---

## Passo 3: Gerar o Token de Autorização

### 3.1 Construir a URL de Autorização

Agora você precisa gerar um token de acesso para fazer requisições em nome do usuário.

Use a seguinte URL, substituindo `SUA_API_KEY_AQUI` pela sua API Key:

```
https://trello.com/1/authorize?expiration=never&name=AppDio&scope=read,write&response_type=token&key=SUA_API_KEY_AQUI
```

### 3.2 Parâmetros Explicados

| Parâmetro | Valor | Descrição |
|-----------|-------|-----------|
| `expiration` | `never` | Token não expira<br>Opções: `1hour`, `1day`, `30days`, `never` |
| `name` | `AppDio` | Nome do aplicativo (use o mesmo do Passo 1) |
| `scope` | `read,write` | Permissões solicitadas<br>Opções: `read`, `write`, `account` |
| `response_type` | `token` | Tipo de resposta (sempre `token`) |
| `key` | `SUA_API_KEY` | Sua API Key obtida no Passo 2 |

### 3.3 Exemplo de URL Completa

Se sua API Key for `abc123def456ghi789`, a URL ficaria:

```
https://trello.com/1/authorize?expiration=never&name=AppDio&scope=read,write&response_type=token&key=abc123def456ghi789
```

### 3.4 Escopos de Permissão Disponíveis

| Escopo | Descrição |
|--------|-----------|
| `read` | Permite ler informações de boards, cards, listas, etc. |
| `write` | Permite criar, editar e deletar recursos |
| `account` | Permite acesso a informações da conta do usuário |

Para múltiplos escopos, separe com vírgula: `scope=read,write,account`

---

## Passo 4: Autorizar o Aplicativo

### 4.1 Acessar a URL de Autorização

1. Cole a URL completa (com sua API Key) no navegador

2. Pressione **Enter**

### 4.2 Revisar Permissões

Você será redirecionado para uma página de autorização do Trello que mostrará:

- ✅ Nome do aplicativo (ex: "AppDio")
- ✅ Permissões solicitadas (read, write)
- ✅ Lista de boards e organizações acessíveis
- ✅ Duração do token (never = sem expiração)

### 4.3 Conceder Acesso

1. Revise cuidadosamente as permissões

2. Se estiver de acordo, clique no botão **"Permitir"** ou **"Allow"**

3. Você será redirecionado para uma página de sucesso

---

## Passo 5: Obter o Token

### 5.1 Copiar o Token

Após autorizar, o Trello exibirá seu **Token de Acesso** em texto simples na página.

O token será uma string alfanumérica longa, similar a:

```
a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0u1v2w3x4y5z6a7b8c9d0e1f2
```

### 5.2 Guardar com Segurança

**⚠️ CRÍTICO: Copie e guarde esse token imediatamente!**

Você precisará dele para todas as requisições à API. Se perder o token, será necessário gerar um novo seguindo os Passos 3 e 4 novamente.

---

### Bibliotecas Python
- **py-trello:** https://github.com/sarumont/py-trello
---

**Última atualização:** Fevereiro 2026  
**Versão da API Trello:** v1  
**Python:** 3.7+

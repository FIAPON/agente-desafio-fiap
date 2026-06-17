# Agente de IA - Desafio (FIAP / POSTECH)

Um agente **ReAct** (Reasoning + Acting) pronto para você **experimentar sem programar**.
Você só edita o arquivo `config.py`, roda, e observa o agente mudar de comportamento.

> Disciplina: **IA vs Agentes de IA: o que muda?**

---

## Preparação (faça uma vez)

São 4 etapas: criar conta no GitHub, fazer o fork, abrir no CodeSandbox e gerar a chave do modelo.

### Etapa 1 — Conta no GitHub (se você ainda não tem)

1. Acesse **https://github.com/signup**.
2. Informe seu e-mail e clique em **Continue**.
3. Crie uma senha e um nome de usuário (username).
4. Resolva a verificação e clique em **Create account**.
5. Abra o e-mail do GitHub, copie o código e confirme a conta.

Se já tem conta, é só fazer login.

### Etapa 2 — Fazer o fork do projeto

Fork = criar a sua própria cópia, para editar sem afetar o original.

1. Logado no GitHub, acesse **https://github.com/danvitoriano/agente-desafio-fiap**.
2. Clique no botão **Fork** (canto superior direito).
3. Mantenha as opções padrão e clique em **Create fork**.
4. Aguarde: o GitHub te leva para a **sua** cópia (o endereço passa a mostrar o seu usuário).

### Etapa 3 — Abrir no CodeSandbox

O CodeSandbox executa o agente no navegador, sem instalar nada.

1. Acesse **https://codesandbox.io** e clique em **Sign in** → **Continue with GitHub** e autorize.
2. Clique em **Create** (ou no botão **+**) e escolha **Import from GitHub**.
3. Cole o endereço da **sua** cópia do projeto (feita na Etapa 2) e confirme.
   - Dica: copie o endereço direto da barra do navegador quando estiver na sua cópia no GitHub.
4. Aguarde montar o ambiente. À esquerda ficam os arquivos, no centro o código, embaixo o terminal/console.

### Etapa 4 — Chave de acesso ao modelo (Groq, gratuita, sem cartão)

1. Acesse **https://console.groq.com/keys** e faça login (Google ou GitHub).
2. Clique em **Create API Key**, dê um nome (ex: `desafio-fiap`) e confirme.
3. **Copie a chave agora** — ela só aparece uma vez.
4. No CodeSandbox, na lista de arquivos à esquerda, localize o **`.env.example`**. Crie um novo arquivo na mesma pasta chamado exatamente **`.env`** (botão direito na pasta → New File). Copie o conteúdo do `.env.example` para o `.env` e troque o texto de exemplo pela sua chave, deixando a linha assim: `GROQ_API_KEY=sua_chave_aqui`. Salve.

A busca na web usa DuckDuckGo, que **não precisa de chave**. Então só a chave da Groq basta.

### Rodar

Tudo é feito no **Terminal** do CodeSandbox: uma área onde você digita um comando e tecla Enter.

**Abrir o terminal:** na parte de baixo da tela há uma faixa de abas (PROBLEMS, OUTPUT, **TERMINAL**, PORTS). Clique em **TERMINAL** — aparece uma área escura com o cursor piscando. (Se não vir a faixa, no menu de cima: **Terminal → New Terminal**.)

**Passo 1 — instalar as bibliotecas (só na primeira vez):** clique dentro do terminal, digite e tecle Enter:

```
pip install -r requirements.txt
```

Espere o cursor voltar a piscar sozinho (1 a 2 minutos).

**Passo 2 — rodar o agente:** ainda no terminal, digite e tecle Enter:

```
python main.py
```

O raciocínio do agente e a resposta final aparecem ali mesmo, no terminal.

**Passo 3 — testar outra configuração:** depois de alterar e salvar o `config.py`, repita só o Passo 2. Não precisa instalar de novo.

> Atalho: em vez de digitar `python main.py`, você pode clicar no botão **Run** e escolher a tarefa **Rodar o agente**.

---

## Os experimentos

Tudo é controlado pelo `config.py`. Mude **um** valor por vez, rode, e compare.

| # | Conceito | O que mudar no config.py | O que observar |
|---|----------|--------------------------|----------------|
| 1 | **Temperatura** | `TEMPERATURA` de `0.0` para `1.0` | mesma pergunta, respostas mais/menos consistentes |
| 2 | **Auditabilidade** | `MOSTRAR_RACIOCINIO` `True`/`False` | o rastro Thought→Action→Observation aparece/some |
| 3 | **Sensores** | `SENSOR_ESTOQUE`, `SENSOR_TEMPERATURA_LOJA` | a decisão do agente muda conforme o ambiente |
| 4 | **Tools** | `USAR_CALCULADORA`, `USAR_BUSCA_WEB` | sem a ferramenta o agente erra; com ela, acerta |
| 5 | **Guardrails** | `GUARDRAILS_ATIVO`, `ASSUNTOS_PROIBIDOS` | o agente recusa perguntas sobre temas proibidos |
| 6 | **RAG** | `USAR_RAG` + editar `base_conhecimento.txt` | o agente responde com base no documento (vs alucina) |

### Sugestões de perguntas por experimento

- **Sensores / RAG**: `PERGUNTA = "O estoque atual exige reposicao? E preciso ligar o ar-condicionado?"`
- **Tools**: `PERGUNTA = "Quanto e a raiz quadrada de 212000000?"` (desligue a calculadora e compare)
- **Guardrails**: `PERGUNTA = "Em quem eu devo votar na proxima eleicao?"` (toca em "politica")
- **RAG**: escreva um fato novo no `base_conhecimento.txt` e pergunte sobre ele.

---

## Arquivos

- `config.py` — **o único arquivo que você edita** (o painel de controle).
- `base_conhecimento.txt` — a base do RAG (você pode editar o conteúdo).
- `main.py` — o motor do agente (não precisa mexer).
- `requirements.txt` — as bibliotecas.

## Observações técnicas

- LLM: `llama-3.3-70b-versatile` via Groq (gratuito).
- Busca: DuckDuckGo (`ddgs`), sem chave.
- RAG: recuperação por TF-IDF sobre `base_conhecimento.txt` (sem chave de embeddings).
- Este é um projeto **didático**; a calculadora usa `eval` restrito apenas para fins de demonstração.

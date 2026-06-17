# Agente de IA - Desafio (FIAP / POSTECH)

Um agente **ReAct** (Reasoning + Acting) pronto para você **experimentar sem programar**.
Você só edita o arquivo `config.py`, roda, e observa o agente mudar de comportamento.

> Disciplina: **IA vs Agentes de IA: o que muda?**

---

## 1. O que você vai precisar (1 chave gratuita, sem cartão)

1. Acesse **https://console.groq.com/keys**
2. Faça login (Google/GitHub) — é gratuito e **não pede cartão de crédito**.
3. Clique em **Create API Key**, copie a chave gerada.

A busca na web já usa DuckDuckGo, que **não precisa de chave**. Então é só essa.

## 2. Configurar a chave no CodeSandbox

- No CodeSandbox, abra o painel **Secrets / Environment Variables**.
- Crie uma variável chamada `GROQ_API_KEY` e cole a sua chave.
- (Rodando no seu computador? Renomeie `.env.example` para `.env` e cole a chave lá.)

## 3. Rodar

Clique em **Run** (ou no terminal: `python main.py`).
Você verá no console todo o "pensamento" do agente e a resposta final.

---

## 4. Os experimentos

Tudo é controlado pelo `config.py`. Mude um valor por vez, rode, e compare.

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

## 5. Arquivos

- `config.py` — **o único arquivo que você edita** (o painel de controle).
- `base_conhecimento.txt` — a base do RAG (você pode editar o conteúdo).
- `main.py` — o motor do agente (não precisa mexer).
- `requirements.txt` — as bibliotecas.

## Observações técnicas

- LLM: `llama-3.3-70b-versatile` via Groq (gratuito).
- Busca: DuckDuckGo (`ddgs`), sem chave.
- RAG: recuperação por TF-IDF sobre `base_conhecimento.txt` (sem chave de embeddings).
- Este é um projeto **didático**; a calculadora usa `eval` restrito apenas para fins de demonstração.

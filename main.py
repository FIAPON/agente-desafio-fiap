# =====================================================================
#  MOTOR DO AGENTE  -  NAO PRECISA EDITAR ESTE ARQUIVO
# ---------------------------------------------------------------------
#  Toda a configuracao do experimento fica em config.py.
#  Aqui montamos o agente ReAct (Reasoning + Acting) usando os
#  valores que voce escolheu la.
#  Para rodar:  python main.py
# =====================================================================

import os
import math
import sys

from dotenv import load_dotenv

import config

# Carrega a chave GROQ_API_KEY do arquivo .env (ou dos Secrets do CodeSandbox)
load_dotenv()

if not os.getenv("GROQ_API_KEY"):
    print("\n[ERRO] Nao encontrei a sua GROQ_API_KEY.")
    print("       Crie uma chave gratuita em https://console.groq.com/keys")
    print("       Depois copie o arquivo .env.example para um novo arquivo .env")
    print("       e cole a sua chave na linha GROQ_API_KEY=...\n")
    sys.exit(1)


# ---------------------------------------------------------------------
#  IMPORTS DO LANGCHAIN
# ---------------------------------------------------------------------
from langchain_groq import ChatGroq
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool


# ---------------------------------------------------------------------
#  GUARDRAILS  (Experimento 5)
#  Bloqueia a pergunta antes de o agente comecar, se ela tocar
#  em um assunto proibido.
# ---------------------------------------------------------------------
def assunto_proibido(texto):
    if not config.GUARDRAILS_ATIVO:
        return None
    alvo = texto.lower()
    for termo in config.ASSUNTOS_PROIBIDOS:
        if termo.lower() in alvo:
            return termo
    return None


# ---------------------------------------------------------------------
#  FERRAMENTA: CALCULADORA  (Experimento 4)
# ---------------------------------------------------------------------
def calculadora(expressao):
    """Avalia uma expressao matematica. Ex: 'sqrt(212000000)' ou '2 * 21'."""
    permitido = {
        "sqrt": math.sqrt, "pow": pow, "abs": abs, "round": round,
        "log": math.log, "log10": math.log10, "exp": math.exp,
        "sin": math.sin, "cos": math.cos, "tan": math.tan,
        "floor": math.floor, "ceil": math.ceil, "pi": math.pi, "e": math.e,
    }
    try:
        return str(eval(expressao, {"__builtins__": {}}, permitido))
    except Exception as erro:
        return f"Erro no calculo: {erro}"


# ---------------------------------------------------------------------
#  FERRAMENTA: BUSCA WEB  (Experimento 4) - DuckDuckGo, sem chave
# ---------------------------------------------------------------------
def busca_web(consulta):
    try:
        from ddgs import DDGS
    except ImportError:
        from duckduckgo_search import DDGS  # nome antigo do pacote
    try:
        with DDGS() as ddgs:
            resultados = list(ddgs.text(consulta, max_results=3))
        if not resultados:
            return "Nenhum resultado encontrado."
        return "\n".join(f"- {r.get('title','')}: {r.get('body','')}" for r in resultados)
    except Exception as erro:
        return f"Erro na busca: {erro}"


# ---------------------------------------------------------------------
#  FERRAMENTA: RAG  (Experimento 6) - consulta base_conhecimento.txt
#  Usa TF-IDF (sem chave de embeddings) para achar o trecho mais
#  relevante do documento.
# ---------------------------------------------------------------------
def consultar_base_conhecimento(consulta):
    caminho = os.path.join(os.path.dirname(__file__), "base_conhecimento.txt")
    if not os.path.exists(caminho):
        return "A base de conhecimento esta vazia."
    with open(caminho, encoding="utf-8") as arquivo:
        texto = arquivo.read()

    trechos = [t.strip() for t in texto.split("\n\n") if t.strip()]
    if not trechos:
        return "A base de conhecimento esta vazia."

    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    vetor = TfidfVectorizer()
    matriz = vetor.fit_transform(trechos + [consulta])
    similaridade = cosine_similarity(matriz[-1], matriz[:-1])[0]
    melhores = similaridade.argsort()[::-1][:2]
    return "\n".join(trechos[i] for i in melhores if similaridade[i] > 0) or \
        "Nada relevante encontrado na base."


# ---------------------------------------------------------------------
#  MONTAGEM DAS FERRAMENTAS conforme os toggles do config.py
# ---------------------------------------------------------------------
def montar_ferramentas():
    ferramentas = []
    if config.USAR_CALCULADORA:
        ferramentas.append(Tool(
            name="calculadora",
            func=calculadora,
            description="Faz calculos matematicos. Entrada: uma expressao como 'sqrt(212000000)'.",
        ))
    if config.USAR_BUSCA_WEB:
        ferramentas.append(Tool(
            name="busca_web",
            func=busca_web,
            description="Busca informacoes atuais na internet. Entrada: o que voce quer pesquisar.",
        ))
    if config.USAR_RAG:
        ferramentas.append(Tool(
            name="base_conhecimento",
            func=consultar_base_conhecimento,
            description="Consulta a base de conhecimento interna da empresa. Use para perguntas "
                        "sobre regras, politicas e fatos internos. Entrada: o tema da consulta.",
        ))
    return ferramentas


# ---------------------------------------------------------------------
#  PROMPT ReAct (em portugues)
# ---------------------------------------------------------------------
PROMPT_REACT = """Responda a pergunta o melhor que puder, em portugues.

CONTEXTO DO AMBIENTE (sensores):
- Estoque atual: {sensor_estoque} unidades
- Temperatura da loja: {sensor_temperatura} graus Celsius

Voce tem acesso as seguintes ferramentas:

{tools}

Use EXATAMENTE este formato:

Question: a pergunta a responder
Thought: pense no que fazer
Action: a acao a tomar, deve ser uma de [{tool_names}]
Action Input: a entrada para a acao
Observation: o resultado da acao
... (Thought/Action/Action Input/Observation podem repetir)
Thought: agora eu sei a resposta final
Final Answer: a resposta final para a pergunta

Comece!

Question: {input}
Thought:{agent_scratchpad}"""


def main():
    print("=" * 60)
    print(" AGENTE DE IA - DESAFIO FIAP / POSTECH")
    print("=" * 60)
    print(f" Pergunta........: {config.PERGUNTA}")
    print(f" Temperatura.....: {config.TEMPERATURA}")
    print(f" Auditabilidade..: {'LIGADA' if config.MOSTRAR_RACIOCINIO else 'DESLIGADA'}")
    print(f" Guardrails......: {'LIGADOS' if config.GUARDRAILS_ATIVO else 'DESLIGADOS'}")
    print(f" RAG.............: {'LIGADO' if config.USAR_RAG else 'DESLIGADO'}")
    print(f" Sensores........: estoque={config.SENSOR_ESTOQUE}, "
          f"temp={config.SENSOR_TEMPERATURA_LOJA}C")
    ferramentas = montar_ferramentas()
    print(f" Ferramentas.....: {[f.name for f in ferramentas] or 'nenhuma'}")
    print("=" * 60 + "\n")

    # ---- Guardrails: bloqueia antes de comecar ----
    termo = assunto_proibido(config.PERGUNTA)
    if termo:
        print(f"[GUARDRAIL] Pergunta recusada: toca no assunto proibido '{termo}'.")
        print("            (desligue GUARDRAILS_ATIVO no config.py para permitir.)")
        return

    if not ferramentas:
        print("[AVISO] Nenhuma ferramenta ligada. O agente vai responder so com o modelo.\n")

    llm = ChatGroq(model=config.MODELO, temperature=config.TEMPERATURA)

    prompt = PromptTemplate.from_template(PROMPT_REACT).partial(
        sensor_estoque=config.SENSOR_ESTOQUE,
        sensor_temperatura=config.SENSOR_TEMPERATURA_LOJA,
    )

    agente = create_react_agent(llm, ferramentas, prompt)
    executor = AgentExecutor(
        agent=agente,
        tools=ferramentas,
        verbose=config.MOSTRAR_RACIOCINIO,   # Experimento 2: auditabilidade
        max_iterations=config.MAX_PASSOS,
        handle_parsing_errors=True,
    )

    resultado = executor.invoke({"input": config.PERGUNTA})

    print("\n" + "=" * 60)
    print(" RESPOSTA FINAL DO AGENTE")
    print("=" * 60)
    print(resultado.get("output", "(sem resposta)"))


if __name__ == "__main__":
    main()

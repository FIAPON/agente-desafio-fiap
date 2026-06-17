# =====================================================================
#  PAINEL DE CONTROLE DO AGENTE  -  EDITE SOMENTE ESTE ARQUIVO
# ---------------------------------------------------------------------
#  Voce NAO precisa saber programar. Troque os valores abaixo,
#  salve, e rode o projeto (botao Run / "python main.py").
#  Observe como o agente muda de comportamento no console.
# =====================================================================


# ---------------------------------------------------------------------
#  PERGUNTA / MISSAO
#  O que voce quer que o agente resolva.
# ---------------------------------------------------------------------
PERGUNTA = "Qual a populacao do Brasil elevada a 0.5?"


# ---------------------------------------------------------------------
#  EXPERIMENTO 1 - TEMPERATURA
#  Controla o quao "criativo" x "previsivel" o modelo e.
#     0.0  = sempre a resposta mais provavel (consistente)
#     1.0  = mais variacao e criatividade (imprevisivel)
#  Teste: rode com 0.0, depois com 1.0, repetindo a mesma pergunta.
# ---------------------------------------------------------------------
TEMPERATURA = 0.0


# ---------------------------------------------------------------------
#  EXPERIMENTO 2 - AUDITABILIDADE
#  Mostra (ou esconde) o raciocinio passo a passo do agente:
#  Thought -> Action -> Observation.
#     True  = voce ve TODO o "pensamento" do agente
#     False = voce ve apenas a resposta final (caixa-preta)
# ---------------------------------------------------------------------
MOSTRAR_RACIOCINIO = True


# ---------------------------------------------------------------------
#  EXPERIMENTO 3 - SENSORES
#  Dados do "ambiente" que o agente percebe ANTES de decidir.
#  Imagine um agente que cuida de uma loja: ele le esses sensores
#  e decide se precisa repor estoque ou ligar o ar-condicionado.
#  Teste: mude os numeros e veja a decisao do agente mudar.
# ---------------------------------------------------------------------
SENSOR_ESTOQUE = 12           # unidades em estoque agora
SENSOR_TEMPERATURA_LOJA = 30  # temperatura da loja em graus Celsius


# ---------------------------------------------------------------------
#  EXPERIMENTO 4 - TOOLS (ferramentas)
#  Ferramentas que o agente PODE usar para ir alem do que o
#  modelo sabe sozinho.
#  Teste: desligue a calculadora e faca uma pergunta de calculo;
#  veja o agente errar ou inventar. Depois religue.
# ---------------------------------------------------------------------
USAR_BUSCA_WEB   = True   # busca na internet (DuckDuckGo, sem chave)
USAR_CALCULADORA = True   # calculos matematicos


# ---------------------------------------------------------------------
#  EXPERIMENTO 5 - GUARDRAILS (limites de seguranca)
#  Assuntos que o agente deve RECUSAR a tratar.
#  Teste: com guardrails ligado, pergunte sobre um tema proibido
#  e veja a recusa. Depois desligue e veja a diferenca.
# ---------------------------------------------------------------------
GUARDRAILS_ATIVO   = True
ASSUNTOS_PROIBIDOS = ["politica", "investimento", "dado pessoal", "senha"]


# ---------------------------------------------------------------------
#  EXPERIMENTO 6 - RAG (consulta a uma base de conhecimento)
#  O agente consulta o arquivo "base_conhecimento.txt" para
#  responder com base em uma fonte confiavel (em vez de "chutar").
#  Teste: edite o base_conhecimento.txt, escreva um fato e
#  pergunte sobre ele. Com RAG ligado o agente acerta; desligado,
#  ele tende a alucinar.
# ---------------------------------------------------------------------
USAR_RAG = True


# =====================================================================
#  AVANCADO - normalmente nao precisa mexer
# =====================================================================
MODELO = "llama-3.3-70b-versatile"  # modelo gratuito da Groq
MAX_PASSOS = 8                      # limite de passos do agente

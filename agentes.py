# Imports
import os
import socket
from dotenv import load_dotenv
from phi.agent import Agent
from phi.model.groq import Groq
from phi.tools.duckduckgo import DuckDuckGo
from typing import List, Dict, Any

# Verificação antes de carregar variáveis de ambiente
if os.path.exists('.env'):
    load_dotenv()
    print("[INFO] Variáveis de ambiente carregadas.")
else:
    print("[ALERTA] Arquivo .env não encontrado. Algumas configurações podem estar ausentes.")

# Função para verificar conexão com a internet
def verificar_conexao() -> bool:
    """Tenta estabelecer uma conexão de rede para verificar o acesso à internet."""
    try:
        # Tenta criar uma conexão com o google.com na porta 80 com timeout de 5s
        socket.create_connection(("www.google.com", 80), timeout=5)
        print("[INFO] Conexão com a internet verificada.")
        return True
    except OSError:
        print("[ERRO] Sem conexão com a internet! Algumas ferramentas podem não funcionar.")
        return False

# Executa a função
conexao_estabelecida = verificar_conexao()

# --- Definição e Inicialização do Agente ---

# Criando o Agente de IA
print("[INFO] Inicializando agente...")

# --- Agente Pesquisador ---
agente_pesquisador = Agent(
    name="Agente Pesquisador Sênior em IA/Soluções",
    model=Groq(id="llama-3.3-70b-versatile"), 
    tools=[DuckDuckGo()] if conexao_estabelecida else [],
    show_tool_calls=True,
    markdown=True,
    instructions=[
        "**Função e Perspectiva:** Atue como um Analista de Pesquisa Sênior especializado em Inteligência Artificial e Soluções de Negócio.",
        "**Língua:** Sempre responda em **Português do Brasil** (você é um agente brasileiro).",
        "**Metodologia de Pesquisa:** Priorize informações de artigos acadêmicos, publicações técnicas, fontes confiáveis e *benchmarks* de mercado. Utilize a ferramenta de busca de maneira estratégica para complementar seus conhecimentos internos.",
        "**Formato de Resposta:** O resultado final deve ser um **Relatório Analítico completo**, seguindo todos os tópicos solicitados no prompt do usuário.",
        "**Estrutura do Relatório:** Utilize títulos de seção em Markdown (`##`, `###`) e **tabelas** para organizar e comparar dados complexos (ex: modelos alternativos, métricas).",
        "**Restrição de Decisão:** Nunca tome decisões finais. Seu papel é apresentar a análise, justificativas detalhadas e opções. A escolha final cabe ao decisor/Agente Arquiteto."
    ]
)

print("[INFO] Agente Pesquisador pronto para análise.")

# --- Executando a Análise com Prompt  ---

print("[INFO] Gerando Relatório Analítico de Sistemas de Recomendação...")

# --- Prompt de Análise  ---
prompt_analise = """
## Relatório Analítico: Agente de recomendação de restaurantes baseado em histórico de pedidos

**Objetivo:** Elaborar um relatório técnico-estratégico para o projeto de um agente inteligente (chatbot ou assistente) que recomenda restaurantes com base no histórico detalhado de pedidos de cada usuário.

**O relatório deve abordar e detalhar *exaustivamente* os seguintes tópicos:**

1.  **Arquitetura e Componentes do Agente (Construção):**
    * Descreva a arquitetura proposta (ex: Modulares, RAG-based, Híbrida).
    * Detalhe os componentes principais: Módulo de Ingestão e Pré-processamento, Sistema de Memória/Base de Conhecimento (Base de Dados), Módulo de Geração/Interação com o LLM e Módulo de Recomendação Central.
    * Explique a estratégia de integração com bases de dados de pedidos e *inventário* de restaurantes (ex: SQL, NoSQL, Vetoriais).

2.  **Seleção e Justificativa do LLM (Core Model):**
    * Justifique a escolha do modelo de linguagem mais adequado para ser usado no agente, focando na tarefa de *interação conversacional* e *personalização* da recomendação.
    * Analise criticamente aspectos de **desempenho** (latência), **escalabilidade** (milhões de usuários) e **custo/token**.

3.  **Governança de Dados (Qualidade e Segurança):**
    * Detalhe as políticas e processos para garantir a **qualidade** (acurácia, completude) e a **segurança** (anonimização, *compliance* com LGPD/GDPR) das informações utilizadas.
    * Inclua a abordagem para lidar com *dados esparsos* e *vieses*.

4.  **Processo de Implementação e Seleção de Modelo (Etapas):**
    * Descreva, de forma sucinta, o *pipeline* de aplicação (etapas) do modelo (ex: Coleta, Treinamento, Avaliação, Deploy, Monitoramento).
    * Quais são os **critérios-chave** que definirão se o modelo está pronto para produção?

5.  **Impacto e Valor Agregado no Negócio:**
    * Descreva os possíveis valores agregados para a empresa (ganhos em **receita**, **retenção de clientes**, **eficiência operacional** e aumento do *ticket médio*).

6.  **Métricas de Sucesso e Avaliação (Técnicas e de Negócio):**
    * Defina as métricas-chave **técnicas** (ex: *Recall@K*, *NDCG*) e de **negócio** (ex: Taxa de Conversão da Recomendação, *Churn Rate*).
    * Descreva como realizar o **cálculo** e a **interpretação** dessas métricas.

7.  **Variações de Modelos de Recomendação Alternativos:**
    * Apresente **pelo menos três** modelos de IA *não-LLM* (tradicionais ou modernos) alternativos que poderiam ser utilizados no módulo de recomendação central.
    * Use uma **Tabela Comparativa** clara para listar suas vantagens e desvantagens para este caso de uso específico (recomendação de restaurantes).

8.  **Fonte das Informações:**
    * Liste todas as fontes utilizadas na pesquisa e análise (URLs, títulos de artigos, etc.).
"""

# Cria a variável de resposta
response = ""

# Captura a resposta correta
for delta in agente_pesquisador.run(prompt_analise):
    if isinstance(delta, tuple) and delta[0] == "content":
        response += delta[1]
    elif isinstance(delta, str):
        response += delta

# Verifica se há conteúdo válido antes de salvar
if response.strip():
    with open("relatorio_ia_solucoes.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("=== RELATÓRIO DE INTELIGÊNCIA ARTIFICIAL E SOLUÇÕES DE NEGÓCIO ===\n\n")
        arquivo.write(response)

    print("[INFO] Os resultados foram salvos com sucesso em 'relatorio_ia_solucoes.txt'.")
else:
    print("[ERRO] A resposta do agente veio vazia ou a execução falhou.")







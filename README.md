[![phidata-2.7.10](https://img.shields.io/badge/phidata-2.7.10-%23282C34?logo=python&logoColor=white)](https://phidata.io/)[![groq-0.16.0](https://img.shields.io/badge/groq-0.16.0-%23000000?logo=groq)](https://groq.com/)[![llama-3.3-70b-versatile](https://img.shields.io/badge/LLaMA_3.3_70B-versatile-%234C5D94?logo=llama)](https://groq.com/)[![duckduckgo-search-7.3.0](https://img.shields.io/badge/DuckDuckGo-7.3.0-%23DE5833?logo=duckduckgo)](https://pypi.org/project/duckduckgo-search/)[![python-dotenv-1.0.1](https://img.shields.io/badge/python--dotenv-1.0.1-%23F7DF1E?logo=python&logoColor=black)](https://pypi.org/project/python-dotenv/)

![Imagem](images/agent.png)


# 🔍 Agente de Pesquisa Estratégica: Recomendação de Restaurantes (`agent_researcher`)

## 🏢 Sobre o Projeto

O `agent_researcher` é um projeto que implementa um **Agente de IA** com o objetivo de gerar *relatórios analíticos e estratégicos*. A tarefa específica é atuar como um **Analista de Pesquisa em IA/Soluções** para detalhar a arquitetura e a estratégia de implementação de um **Agente Inteligente de Recomendação de Restaurantes** baseado no histórico detalhado de pedidos de cada usuário.

---

## 🎯 Problema de Negócio

A meta é fornecer uma **base técnica e estratégica sólida** para a equipe de arquitetura de IA, respondendo a questões cruciais sobre a implementação de um sistema de recomendação conversacional, incluindo:

* Como integrar o **LLM** (Large Language Model) com bancos de dados complexos de pedidos (SQL/NoSQL/Vetoriais)?
* Quais LLMs são mais adequados em termos de **latência, escalabilidade e custo/token**?
* Quais são as melhores **métricas de sucesso** (técnicas e de negócio) para avaliar a performance da recomendação?
* Quais **modelos tradicionais** alternativos (não-LLM) podem ser usados e quais suas vantagens/desvantagens?

---

## 🧠 Solução Proposta

O **Agente Pesquisador** é a solução para consolidar conhecimentos complexos em um formato acessível e estruturado:

* **Agente Conversacional:** Implementado usando o framework **phidata**.
* **Core Model:** Utiliza o **LLaMA 3.3-70b-versatile** via **Groq** para raciocínio rápido e geração de conteúdo de alta qualidade.
* **Recurso de Pesquisa:** Integração com **DuckDuckGo** para buscar artigos acadêmicos, benchmarks e fontes externas confiáveis.
* **Output:** Um **Relatório Analítico Completo** (`relatorio_ia_solucoes.txt`) em Português do Brasil, seguindo uma estrutura técnica e estratégica rigorosa.

---

## 🗺️ Estratégia do Relatório

O relatório é estruturado para cobrir as seguintes áreas cruciais de um projeto de IA:

### 1. 🏗️ Arquitetura e Componentes
Detalhes sobre a arquitetura (Híbrida/RAG-based), módulos de ingestão, memória e recomendação central.

### 2. 🤖 Seleção e Justificativa do LLM
Análise crítica de desempenho (latência), escalabilidade e custo para a escolha do LLM central.

### 3. 🛡️ Governança de Dados
Políticas de qualidade, segurança (LGPD/GDPR), anonimização e estratégias para lidar com vieses.

### 4. 🔀 Processo de Implementação
Descrição do pipeline (Coleta, Treinamento, Deploy, Monitoramento) e critérios-chave para produção.

### 5. 💰 Impacto e Valor Agregado
Análise de ganhos potenciais em receita, retenção, eficiência operacional e aumento do *ticket médio*.

### 6. 📊 Métricas de Sucesso
Definição, cálculo e interpretação de métricas **técnicas** (*Recall@K*, *NDCG*) e de **negócio** (Taxa de Conversão).

### 7. 🧪 Modelos de Recomendação Alternativos
Apresentação de modelos **não-LLM** (ex: Filtros Colaborativos, *Matrix Factorization*) e suas vantagens/desvantagens.

---

## 📦 Entregáveis

* **`seu_arquivo.py`:** O código fonte do Agente Pesquisador.
* **`requirements.txt`:** Lista minimalista de dependências.
* **`relatorio_ia_solucoes.txt`:** O relatório final gerado pelo agente.


Fim.



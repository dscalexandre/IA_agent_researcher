# CRIAR AMBIENTE VIRTUAL NA PASTA DO PROJETO
# Execute no PowerShell 

## 1. CRIAR O ARQUIVO 'setup.ps1'

# 2. CRIAR AMBIENTE VIRTUAL (.venv)
py -3.12 -m venv .venv

# 3. ATIVAR AMBIENTE VIRTUAL
# (Execute na pasta do projeto)
.\.venv\Scripts\Activate.ps1

# 4. ATUALIZAR O PIP
python -m pip install --upgrade pip

# 5. INSTALAR DEPENDÊNCIAS
pip install -r requirements.txt

# 6. EXECUTAR O SCRIPT
# .\setup.ps1

## 4. REMOVER AMBIENTE VIRTUAL (se necessário)
# deactivate
# Remove-Item -Recurse -Force .venv

## 5. CRIAR CHAVE NO GROQ
# Após criar a chave no Groq, salve-a como variável de ambiente:
# No Windows (PowerShell): .env: GROQ_API_KEY="SUA_CHAVE_AQUI"
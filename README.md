# RAG PDF - Sistema de Perguntas e Respostas sobre PDFs

Sistema de RAG (Retrieval Augmented Generation) que permite fazer perguntas sobre documentos PDF usando embeddings locais.

## 📋 Arquivos

- **criar_db.py**: Cria o banco de dados vetorial a partir dos PDFs na pasta `base/`
- **main.py**: Versão completa com Gemini (API gratuita do Google)
- **main_sem_openai.py**: Versão gratuita que retorna trechos relevantes sem IA generativa

## 🚀 Instalação

1. **Criar e ativar o ambiente virtual:**

```powershell
# Criar venv
python -m venv .venv

# Ativar (PowerShell)
.\.venv\Scripts\Activate.ps1

# Ativar (CMD)
.\.venv\Scripts\activate.bat
```

2. **Instalar dependências:**

```powershell
pip install langchain langchain-community langchain-google-genai langchain-text-splitters faiss-cpu sentence-transformers python-dotenv pypdf
```

## 📚 Como Usar

### 1. Preparar os PDFs

Coloque seus arquivos PDF na pasta `base/`

### 2. Criar o Banco de Dados

```powershell
python criar_db.py
```

Isso vai:
- Ler todos os PDFs da pasta `base/`
- Dividir em chunks de 2000 caracteres
- Criar embeddings usando HuggingFace (local, gratuito)
- Salvar no banco FAISS na pasta `db/`

### 3. Fazer Perguntas

**Opção A - Sem precisar de IA generativa (Totalmente Gratuito):**
```powershell
python main_sem_openai.py
```
Retorna os trechos mais relevantes do PDF.

**Opção B - Com Gemini (API gratuita do Google):**
```powershell
python main.py
```
Gera respostas usando IA do Google Gemini baseadas nos trechos encontrados.

Para usar o `main.py`, crie um arquivo `.env` na raiz:
```
GOOGLE_API_KEY=sua-chave-aqui
```

**Como obter a chave do Gemini (grátis):**
1. Acesse: https://aistudio.google.com/app/apikey
2. Faça login com sua conta Google
3. Clique em "Create API Key"
4. Copie e cole no arquivo `.env`

## 🔧 Tecnologias Utilizadas

- **LangChain**: Framework para aplicações com LLMs
- **Google Gemini 2.5 Flash**: IA generativa gratuita da Google
- **FAISS**: Banco de dados vetorial para busca de similaridade
- **HuggingFace Embeddings**: Modelo `all-MiniLM-L6-v2` para embeddings locais
- **PyPDF**: Leitura de arquivos PDF
- **Python 3.14+**

## ⚙️ Características Técnicas

- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2 (local, ~90MB)
- **Chunk size**: 2000 caracteres com overlap de 500
- **Busca**: Top 4 resultados mais similares
- **Banco**: FAISS (eficiente e rápido)

## 📝 Observações

- O modelo `all-MiniLM-L6-v2` roda localmente e não requer API keys
- FAISS é mais rápido e estável que ChromaDB para Python 3.14+
- Os scores de similaridade do FAISS são diferentes do Chroma (aceita scores > 0)

## 🐛 Troubleshooting

**Erro de import do transformers:**
```powershell
pip install --upgrade sentence-transformers
```

**Erro ao carregar o banco:**
Verifique se a pasta `db/` foi criada executando `criar_db.py` primeiro.

**Performance lenta:**
A primeira execução baixa o modelo (~90MB). Execuções seguintes são rápidas.

## 📄 Licença

Projeto educacional - use livremente! 🚀

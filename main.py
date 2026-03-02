# pip install python-dotenv langchain langchain-google-genai langchain-community faiss-cpu sentence-transformers pypdf
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

CAMINHO_DB = "db"

prompt_template = """
Responda a pergunta do usuário:
{pergunta} 

com base nessas informações abaixo:

{base_conhecimento}"""

def perguntar():
    pergunta = input("Escreva sua pergunta: ")

    # carregar o banco de dados
    funcao_embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    db = FAISS.load_local(CAMINHO_DB, funcao_embedding, allow_dangerous_deserialization=True)

    # comparar a pergunta do usuario (embedding) com o meu banco de dados
    resultados = db.similarity_search_with_relevance_scores(pergunta, k=4)
    
    # Ajuste: FAISS retorna scores diferentes, então usamos threshold mais baixo
    # Scores positivos geralmente indicam relevância (quanto maior, melhor)
    if len(resultados) == 0 or resultados[0][1] < 0:
        print("Não conseguiu encontrar alguma informação relevante na base")
        return
    
    textos_resultado = []
    for resultado in resultados:
        texto = resultado[0].page_content
        textos_resultado.append(texto)
    
    base_conhecimento = "\n\n----\n\n".join(textos_resultado)
    prompt = ChatPromptTemplate.from_template(prompt_template)
    prompt = prompt.invoke({"pergunta": pergunta, "base_conhecimento": base_conhecimento})
    # print(prompt)

    # Usando Gemini (gratuito) - modelos disponíveis: gemini-2.5-flash, gemini-2.0-flash
    modelo = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
    texto_resposta = modelo.invoke(prompt).content
    print("\nResposta da IA:", texto_resposta)



perguntar()
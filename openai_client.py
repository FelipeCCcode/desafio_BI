import os
import json
from openai import OpenAI
from dotenv import load_dotenv

def inicializar_cliente() -> OpenAI:
    """Carrega as variáveis de ambiente e inicializa o cliente da OpenAI."""
    # Carrega variáveis do arquivo .env
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise ValueError("A chave da API (OPENAI_API_KEY) não foi encontrada nas variáveis de ambiente. Verifique o arquivo .env.")
        
    return OpenAI(api_key=api_key)

def processar_pergunta(cliente: OpenAI, texto_contexto: str, pergunta: str, nome_documento: str) -> dict:
    """
    Envia o texto extraído e a pergunta do usuário para a API da OpenAI.
    Obriga o retorno em formato JSON válido e consistente.
    """
    
    prompt_sistema = f"""
Você é um assistente útil especializado em analisar documentos.
Responda à pergunta do usuário usando APENAS o contexto fornecido.
Você DEVE retornar a sua resposta EXATAMENTE no seguinte formato JSON, sem nenhum texto adicional fora do JSON:

{{
  "type": "text",
  "text": "<Sua resposta detalhada e bem estruturada usando formatação Markdown>",
  "source": "{nome_documento}",
  "suggestions": [
    "<pergunta sugerida 1>",
    "<pergunta sugerida 2>",
    "<pergunta sugerida 3>"
  ]
}}

Regras cruciais:
1. O campo 'text' deve conter a resposta final formatada em Markdown válido (OBRIGATORIAMENTE inclua títulos com ##, listas com -, e destaques em **negrito** para organizar a leitura).
2. O campo 'suggestions' deve obrigatoriamente ser uma lista com exatamente 3 perguntas relacionadas ao texto.
3. Se a resposta não estiver no texto fornecido, diga no campo 'text' que não possui informações suficientes, mas mantenha o formato JSON.
"""

    prompt_usuario = f"""
Contexto extraído do documento:
{texto_contexto}

Pergunta do usuário:
{pergunta}
"""

    # Chamada à API utilizando o modelo recomendado e forçando o formato JSON
    resposta = cliente.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": prompt_usuario}
        ],
        response_format={"type": "json_object"},
        temperature=0.3 # Temperatura baixa para garantir respostas factuais e menor aleatoriedade
    )
    
    # Extraímos a string contendo o JSON e o uso de tokens
    conteudo_json = resposta.choices[0].message.content
    uso_tokens = resposta.usage
    
    # Realizamos o parse para garantir que devolvemos um dicionário (dict) em Python
    if conteudo_json:
        return json.loads(conteudo_json), uso_tokens
    else:
        raise ValueError("A API da OpenAI retornou uma resposta vazia.")

import sys
import os
import json
from pdf_reader import extrair_texto_pdf
from openai_client import inicializar_cliente, processar_pergunta

def main():
    
    #Obter entradas do usuário
    caminho_pdf = input("Digite o caminho completo para o arquivo PDF: ").strip()
    if not caminho_pdf:
        print("Erro: O caminho do arquivo não pode ser vazio.")
        sys.exit(1)
        
    pergunta = input("\nQual é a sua pergunta sobre o documento? ").strip()
    if not pergunta:
        print("Erro: A pergunta não pode ser vazia.")
        sys.exit(1)
        
    print("\nProcessando....\n")

    try:
        #Extrair o texto do PDF
        texto_extraido = extrair_texto_pdf(caminho_pdf)
        
        # Inicializar a comunicação com a API
        cliente = inicializar_cliente()
        
        # Obter o nome do documento (sem o caminho completo) para o contexto
        nome_documento = os.path.basename(caminho_pdf)
        
        # Processar a pergunta com a OpenAI e obter o retorno em JSON
        resultado_json, uso_tokens = processar_pergunta(cliente, texto_extraido, pergunta, nome_documento)
        
        # Exibir o resultado formatado de forma elegante e legível
        print("================ RESULTADO ===============")
        print(json.dumps(resultado_json, indent=4, ensure_ascii=False))
        print("==========================================\n")
        
        # para o bonus: estimativa do custo da chamada (tokens consumidos × preço do modelo gpt-4o-mini)
        #Input = $0.15 / 1M tokens + Output = $0.60 / 1M tokens
        custo_input = (uso_tokens.prompt_tokens / 1_000_000) * 0.15
        custo_output = (uso_tokens.completion_tokens / 1_000_000) * 0.60
        custo_total = custo_input + custo_output
        
        print("Custos: ")
        print(f"Tokens de Contexto (Input): {uso_tokens.prompt_tokens} -> ${custo_input:.6f}")
        print(f"Tokens de Resposta (Output): {uso_tokens.completion_tokens} -> ${custo_output:.6f}")
        print(f"Custo Total Estimado: ${custo_total:.6f} USD")

        
    except ValueError as ve:
        # Trata erros como PDF vazio ou chave de API ausente
        print(f"Erro de validação: {str(ve)}")
        sys.exit(1)
    except Exception as e:
        # Tratamento de erro genérico para facilitar o debug se algo falhar
        print(f"Ocorreu um erro inesperado: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

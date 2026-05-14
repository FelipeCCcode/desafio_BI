# PDF Reader - Desafio Técnico

Projeto desenvolvido para o desafio técnico de estágio. O objetivo é ler um arquivo PDF local, extrair seu texto e usar a API da OpenAI para responder perguntas sobre o documento, retornando o resultado no formato JSON exigido.

## Decisões Técnicas

A ideia principal foi manter o projeto o mais simples e direto possível, sem usar frameworks complexos (como LangChain), já que o problema pode ser resolvido de forma eficiente com bibliotecas nativas e requisições simples.

- **Extração de PDF (`pypdf`)**: Escolhido por ser leve e direto ao ponto, sem depender de pacotes externos pesados.
- **OpenAI API (`gpt-4o-mini`)**: Escolhi o `gpt-4o-mini` porque ele é rápido, lida muito bem com interpretação de texto e tem um custo baixíssimo. Para garantir que o JSON não quebre, utilizei o `response_format={"type": "json_object"}` direto na chamada da API, o que força a OpenAI a devolver um JSON 100% válido.

## Estrutura dos Arquivos

- `main.py`: Script principal que gerencia o fluxo de execução e a interação com o usuário via terminal.
- `pdf_reader.py`: Responsável apenas por abrir o arquivo e extrair o texto. Coloquei uma trava de segurança aqui: se o PDF for só imagem ou estiver vazio, ele avisa o usuário antes de gastar requisição da API.
- `openai_client.py`: Concentra a lógica de conexão com a OpenAI e a configuração do sistema de prompts.

## Como rodar o projeto

1. Faça o clone do repositório ou baixe a pasta.
2. Crie um ambiente virtual (recomendado):
   ```bash
   python -m venv venv
   
   # No Windows:
   .\venv\Scripts\activate
   
   # No Linux/Mac:
   source venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Renomeie o arquivo `.env.example` para `.env` e coloque sua chave da API dentro dele:
   ```
   OPENAI_API_KEY=sk-...
   ```
5. Rode o programa:
   ```bash
   python main.py
   ```

## Estimativa de Custos

A tabela de preços base do `gpt-4o-mini` custa por volta de US$ 0.15 por milhão de tokens de entrada e US$ 0.60 por milhão na saída. Em testes práticos, enviar um relatório comum (ex: 20 páginas) e obter uma resposta gera um custo muito menor do que US$ 0.001 por execução.

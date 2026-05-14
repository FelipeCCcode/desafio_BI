import pypdf

def extrair_texto_pdf(caminho_arquivo: str) -> str:
    """Lê um arquivo PDF e extrai todo o texto contido nele."""
    try:
        with open(caminho_arquivo, "rb") as arquivo:
            leitor = pypdf.PdfReader(arquivo)
            texto_completo = ""
            
            for pagina in leitor.pages:
                texto_extraido = pagina.extract_text()
                if texto_extraido:
                    texto_completo += texto_extraido + "\n"
                    
            # Verifica se o texto está vazio (pode ser um PDF escaneado/imagem)
            texto_completo = texto_completo.strip()
            if not texto_completo:
                raise ValueError("O PDF parece estar vazio ou contém apenas imagens. Não foi possível extrair texto.")
                
            return texto_completo
            
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")
    except Exception as e:
        # Repassar o erro para ser tratado no main.py
        raise Exception(f"Erro ao processar o PDF: {str(e)}")

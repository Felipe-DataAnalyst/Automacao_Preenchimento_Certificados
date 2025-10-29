import os
import csv
from PIL import Image, ImageDraw, ImageFont


# 1. ARQUIVOS E PASTAS
ARQUIVO_CSV = r"Dados para preenchimento"
TEMPLATE_IMAGEM = r"Certificado"
PASTA_SAIDA = r"Pasta para salvar"

# 2. CONFIGURAÇÕES DO TEXTO
POSICAO_TEXTO = (998, 660)  # (X, Y) - Eixo Horizontal e Vertical

#    Caminho para o arquivo da fonte (.ttf).
CAMINHO_FONTE = 'arial.ttf'
TAMANHO_FONTE = 80
COR_TEXTO = (18, 54, 98)  # Cor em RGB (Preto = (0, 0, 0))

# --- FIM DAS CONFIGURAÇÕES ---


def gerar_certificados():
    """
    Função principal que lê o CSV e gera os certificados.
    """
    print("Iniciando a geração de certificados...")

    # Verifica se o arquivo de template existe
    if not os.path.exists(TEMPLATE_IMAGEM):
        print(f"ERRO: Arquivo de template '{TEMPLATE_IMAGEM}' não encontrado!")
        print("Por favor, certifique-se de que o template está na mesma pasta que o script.")
        return

    # Verifica se o arquivo CSV existe
    if not os.path.exists(ARQUIVO_CSV):
        print(f"ERRO: Arquivo de lista de nomes '{ARQUIVO_CSV}' não encontrado!")
        return

    # Cria a pasta de saída se ela não existir
    if not os.path.exists(PASTA_SAIDA):
        os.makedirs(PASTA_SAIDA)
        print(f"Pasta '{PASTA_SAIDA}' criada para salvar os certificados.")

    # Tenta carregar a fonte especificada
    try:
        fonte = ImageFont.truetype(CAMINHO_FONTE, TAMANHO_FONTE)
    except IOError:
        print(f"ERRO: Fonte '{CAMINHO_FONTE}' não encontrada!")
        print("Usando fonte padrão.")
        fonte = ImageFont.load_default()

    # Abre o arquivo CSV e processa cada linha
    # Abertura ajustada para UTF-8 e delimitador por ponto e vírgula.
    with open(ARQUIVO_CSV, mode='r', encoding='latin-1', newline='') as arquivo_csv:
        leitor_csv = csv.reader(arquivo_csv, delimiter=';') # Usa ponto e vírgula como separador
        
        try:
            next(leitor_csv)  # Pula a linha do cabeçalho
        except StopIteration:
            print("ERRO: O arquivo CSV está vazio ou não tem cabeçalho.")
            return

        contador = 0
        num_linha = 1 # Começa a contar a partir da linha 2 (após o cabeçalho)
        for linha in leitor_csv:
            num_linha += 1
            
            # Pula a linha se ela não tiver pelo menos 2 colunas
            if len(linha) < 2:
                print(f"AVISO: Pulando linha {num_linha} do CSV (formato inesperado).")
                continue
            
            nome_pessoa = linha[0].strip()
            email_pessoa = linha[1].strip()

            # Pula se nome ou email estiverem vazios
            if not nome_pessoa or not email_pessoa:
                print(f"AVISO: Pulando linha {num_linha} do CSV (nome ou e-mail em branco).")
                continue

            print(f"Gerando certificado para: {nome_pessoa}...")

            # Carrega a imagem do template para cada certificado
            with Image.open(TEMPLATE_IMAGEM) as imagem:
                draw = ImageDraw.Draw(imagem)

                bbox = draw.textbbox((0, 0), nome_pessoa, font=fonte)
                largura_texto = bbox[2] - bbox[0]
                
                posicao_x = POSICAO_TEXTO[0] - (largura_texto / 2)
                posicao_y = POSICAO_TEXTO[1]

                draw.text(
                    (posicao_x, posicao_y),
                    nome_pessoa,
                    fill=COR_TEXTO,
                    font=fonte
                )

                nome_arquivo_saida = os.path.join(PASTA_SAIDA, f'{email_pessoa}.png')
                imagem.save(nome_arquivo_saida)
                contador += 1
            
    print("-" * 30)
    print(f"🎉 Processo finalizado! {contador} certificados foram gerados com sucesso.")
    print(f"Eles estão salvos na pasta: '{PASTA_SAIDA}'")


if __name__ == "__main__":
    gerar_certificados()
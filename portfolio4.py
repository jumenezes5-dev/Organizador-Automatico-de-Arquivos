# Organizador Automático de Arquivos com LOG de Auditoria
import os
import shutil
from datetime import datetime  # Nova biblioteca para pegar data e hora

pasta_alvo = "./bagunca"

tipos_arquivos = {
    "Imagens": [".jpg", ".jpeg", ".png", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt"],
    "Planilhas": [".xlsx", ".csv"],
    "Videos": [".mp4", ".mkv"]
}

if not os.path.exists(pasta_alvo):
    os.makedirs(pasta_alvo)
    print(f"Pasta '{pasta_alvo}' criada! Coloque arquivos nela e rode novamente.")
else:
    # Lista para guardar o histórico do que foi feito
    historico = []
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    historico.append(f"=== RELATÓRIO DE ORGANIZAÇÃO ({data_atual}) ===\n")

    for arquivo in os.listdir(pasta_alvo):
        caminho_arquivo = os.path.join(pasta_alvo, arquivo)

        if os.path.isdir(caminho_arquivo):
            continue

        # PERSONALIZAÇÃO 1: Proteger arquivos importantes
        if "IMPORTANTE" in arquivo.upper():
            msg = f"[IGNORADO] {arquivo} (Arquivo protegido)"
            print(msg)
            historico.append(msg + "\n")
            continue

        _, extensao = os.path.splitext(arquivo)
        extensao = extensao.lower()

        movido = False
        for pasta_destino, extensoes in tipos_arquivos.items():
            if extensao in extensoes:
                caminho_destino = os.path.join(pasta_alvo, pasta_destino)
                os.makedirs(caminho_destino, exist_ok=True)
                shutil.move(caminho_arquivo, os.path.join(caminho_destino, arquivo))
                
                msg = f"[MOVIDO] {arquivo} -> {pasta_destino}/"
                print(msg)
                historico.append(msg + "\n")
                movido = True
                break

        if not movido:
            caminho_outros = os.path.join(pasta_alvo, "Outros")
            os.makedirs(caminho_outros, exist_ok=True)
            shutil.move(caminho_arquivo, os.path.join(caminho_outros, arquivo))
            
            msg = f"[MOVIDO] {arquivo} -> Outros/"
            print(msg)
            historico.append(msg + "\n")

    # PERSONALIZAÇÃO 2: Salvar o relatório em um arquivo .txt
    with open("relatorio_organizacao.txt", "a", encoding="utf-8") as relatorio:
        relatorio.writelines(historico)
        relatorio.write("-" * 45 + "\n")

    print("\n✅ Organização concluída! Confira o arquivo 'relatorio_organizacao.txt'.")
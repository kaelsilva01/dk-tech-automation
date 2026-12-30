from pathlib import Path
from datetime import datetime

PASTA = Path(__file__).resolve().parent.parent / "arquivos"
total_arquivos = 0

data_execucao = datetime.now()
data_formatada = data_execucao.strftime("%d/%m/%Y %H:%M:%S")

CATEGORIAS = {
    ".pdf": "documentos PDF",
    ".jpg": "imagens JPG",
    ".mp3": "áudios MP3",
    ".xlsx": "planilhas",
    ".txt": "texto",
    ".png": "imagens PNG",
    ".jpeg": "imagens JPEG",
    ".mp4": "vídeos MP4",
    ".csv": "arquivos CSV",
    ".zip": "arquivos compactados",
    ".docx": "documentos Word"
}
contadores = {}
desconhecidos = []
arquivos_por_categoria = {}

for arquivos in PASTA.iterdir():
    if arquivos.is_file():
        total_arquivos += 1

        categoria = CATEGORIAS.get(arquivos.suffix.lower())

        if categoria:
            contadores[categoria] = contadores.get(categoria, 0) + 1
            if categoria not in arquivos_por_categoria:
                arquivos_por_categoria[categoria] = []

            arquivos_por_categoria[categoria].append(arquivos.name)
            
        else:
            desconhecidos.append(arquivos.name)
print("______________________")
print(f"Data da execução: {data_formatada}")


for categorias, quantidade in contadores.items():
    print(f"{categorias}: {quantidade}")

if desconhecidos:
   for arquivos in desconhecidos:
       print(f"Arquivos desconhecidos: {arquivos}")
else:
    print("Nenhum arquivo desconhecido encontrado")

ARQUIVO_RELATORIO = PASTA.parent / "relatorio_arquivos.txt"

with open(ARQUIVO_RELATORIO, "w", encoding="utf-8") as arquivo:
    arquivo.write("RELATÓRIO DE CLASSIFICAÇÃO DE ARQUIVOS\n")
    arquivo.write(f"Data da execução: {data_formatada}\n")
    arquivo.write(f"Total de arquivos encontrados: {total_arquivos}\n")
    arquivo.write("\nARQUIVOS POR CATEGORIA:\n")


    for categoria, quantidade in contadores.items():
        arquivo.write(f"\n{categoria} ({quantidade}):\n")

        for nome in arquivos_por_categoria[categoria]:       
            arquivo.write(f"- {nome}\n")

           

    arquivo.write("\nARQUIVOS NÃO IDENTIFICADOS:\n")

    if desconhecidos:
        for nome in desconhecidos:
            arquivo.write(f"{nome}\n")
    else:
        arquivo.write("Nenhum arquivo desconhecido encontrado.\n")
"""ver.py - Converte um ou mais .pgm (P2) em .png para visualizar.
Uso: py ver.py saida.pgm            (gera saida.png)
     py ver.py *.pgm                (converte todos)
Nao precisa instalar nada: usa so a biblioteca padrao do Python."""
import glob
import struct
import sys
import zlib


def pgm_para_png(nome):
    with open(nome) as f:
        t = f.read().split()
    W, H = int(t[1]), int(t[2])
    px = [int(v) for v in t[4:4 + W * H]]
    # cada linha do PNG comeca com o byte 0 (sem filtro)
    dados = b"".join(b"\x00" + bytes(px[i * W:(i + 1) * W]) for i in range(H))

    def bloco(tipo, conteudo):
        c = tipo + conteudo
        return struct.pack(">I", len(conteudo)) + c + struct.pack(">I", zlib.crc32(c))

    png = (b"\x89PNG\r\n\x1a\n"
           + bloco(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 0, 0, 0, 0))
           + bloco(b"IDAT", zlib.compress(dados))
           + bloco(b"IEND", b""))
    saida = nome[:-4] + ".png"
    with open(saida, "wb") as f:
        f.write(png)
    print("Pronto:", saida)


arquivos = []
for arg in sys.argv[1:]:
    arquivos += glob.glob(arg) or [arg]
if not arquivos:
    print("Uso: py ver.py arquivo.pgm")
for a in arquivos:
    pgm_para_png(a)
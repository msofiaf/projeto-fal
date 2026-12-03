"""
transforma.py - Aplica uma matriz 2x2 a uma imagem PGM (P2).

Uso:
    python transforma.py entrada.pgm saida.pgm a11 a12 a21 a22

A matriz e  A = | a11  a12 |
                | a21  a22 |

Regras (enunciado, secao 2.2):
  - centro (cx, cy) = ((W-1)/2, (H-1)/2)
  - pixel (i, j) -> ponto p = (x, y) com x = j - cx e y = cy - i  (y para cima)
  - percorremos a SAIDA e buscamos de onde cada pixel veio: q = A^-1 p
  - origem: j0 = floor(u + cx + 0.5), i0 = floor(cy - v + 0.5)  (pixel mais proximo)
  - fora da imagem -> 0 (preto)
  - se |det A| < 1e-9: imprime SINGULAR, sai com codigo 2 e nao grava nada

Produto, inversa e determinante sao escritos a mao (sem numpy).
"""
import math
import sys


# ---------------------------------------------------------------
# Algebra linear 2x2, escrita a mao
# Uma matriz e uma lista de linhas: [[a11, a12], [a21, a22]]
# ---------------------------------------------------------------

def determinante(A):
    """det A = a11*a22 - a12*a21"""
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def inversa(A):
    """A^-1 = (1/det) * | a22  -a12 |
                        | -a21  a11 |"""
    d = determinante(A)
    return [[A[1][1] / d, -A[0][1] / d],
            [-A[1][0] / d, A[0][0] / d]]


def produto(A, B):
    """Produto de matrizes 2x2: (AB)[i][j] = soma_k A[i][k] * B[k][j]"""
    C = [[0.0, 0.0], [0.0, 0.0]]
    for i in range(2):
        for j in range(2):
            for k in range(2):
                C[i][j] += A[i][k] * B[k][j]
    return C


def aplica(A, p):
    """Matriz vezes vetor: A p"""
    return (A[0][0] * p[0] + A[0][1] * p[1],
            A[1][0] * p[0] + A[1][1] * p[1])


# ---------------------------------------------------------------
# Leitura e escrita de PGM P2
# ---------------------------------------------------------------

def le_pgm(nome):
    with open(nome) as f:
        tokens = []
        for linha in f:
            linha = linha.split("#")[0]      # ignora comentarios, por seguranca
            tokens.extend(linha.split())
    if tokens[0] != "P2":
        raise ValueError("a imagem precisa ser PGM P2 (texto)")
    W, H = int(tokens[1]), int(tokens[2])
    # tokens[3] e o valor maximo (255)
    valores = [int(t) for t in tokens[4:4 + W * H]]
    img = [valores[i * W:(i + 1) * W] for i in range(H)]
    return img, W, H


def grava_pgm(nome, img, W, H):
    with open(nome, "w") as f:
        f.write(f"P2\n{W} {H}\n255\n")
        for linha in img:
            f.write(" ".join(map(str, linha)) + "\n")


# ---------------------------------------------------------------
# A transformacao
# ---------------------------------------------------------------

def transforma(img, W, H, A):
    Ainv = inversa(A)
    cx = (W - 1) / 2
    cy = (H - 1) / 2
    saida = [[0] * W for _ in range(H)]

    for i in range(H):               # percorre os pixels da SAIDA
        for j in range(W):
            # 1. ponto p do pixel (i, j) da saida
            x = j - cx
            y = cy - i
            # 2. q = A^-1 p: de onde esse ponto veio
            u, v = aplica(Ainv, (x, y))
            # 3. pixel de origem mais proximo
            j0 = math.floor(u + cx + 0.5)
            i0 = math.floor(cy - v + 0.5)
            # 4. copia se estiver dentro; senao fica 0 (preto)
            if 0 <= i0 < H and 0 <= j0 < W:
                saida[i][j] = img[i0][j0]
    return saida


def main():
    if len(sys.argv) != 7:
        print("Uso: python transforma.py entrada.pgm saida.pgm a11 a12 a21 a22")
        sys.exit(1)

    entrada, nome_saida = sys.argv[1], sys.argv[2]
    a11, a12, a21, a22 = (float(s) for s in sys.argv[3:7])
    A = [[a11, a12], [a21, a22]]

    if abs(determinante(A)) < 1e-9:
        print("SINGULAR")
        sys.exit(2)

    img, W, H = le_pgm(entrada)
    grava_pgm(nome_saida, transforma(img, W, H, A), W, H)


if __name__ == "__main__":
    main()
"""
experimentos.py - Roda todas as tarefas do projeto e os testes de sanidade.
Gera as imagens em imagens/ e imprime os numeros usados no relatorio.

Uso:  python experimentos.py imagens/morango.pgm
Usa apenas as funcoes de transforma.py (nada de numpy).
"""
import math
import subprocess
import sys

from transforma import (le_pgm, grava_pgm, transforma,
                        produto, inversa, determinante)


def rot(graus):
    t = math.radians(graus)
    return [[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]


def diferenca(img1, img2):
    """(numero de pixels diferentes, diferenca media absoluta)"""
    n, soma, total = 0, 0, 0
    for l1, l2 in zip(img1, img2):
        for a, b in zip(l1, l2):
            total += 1
            soma += abs(a - b)
            if a != b:
                n += 1
    return n, soma / total, total


def mostra(nome, A):
    print(f"  {nome} = [[{A[0][0]:.4f}, {A[0][1]:.4f}], "
          f"[{A[1][0]:.4f}, {A[1][1]:.4f}]]   det = {determinante(A):.4f}")


def main():
    entrada = sys.argv[1] if len(sys.argv) > 1 else "imagens/morango.pgm"
    img, W, H = le_pgm(entrada)
    print(f"Imagem: {entrada} ({W}x{H})\n")

    def salva(nome, im):
        grava_pgm(f"imagens/{nome}.pgm", im, W, H)

    # ---------- 1. Transformacoes basicas ----------
    print("1. Transformacoes basicas")
    R30 = rot(30)
    S = [[1.5, 0.0], [0.0, 0.75]]
    F = [[-1.0, 0.0], [0.0, 1.0]]          # reflexao no eixo y
    Hc = [[1.0, 0.5], [0.0, 1.0]]          # cisalhamento k = 0.5
    for nome, A in [("rotacao30", R30), ("escala", S),
                    ("reflexao", F), ("cisalhamento", Hc)]:
        mostra(nome, A)
        salva(nome, transforma(img, W, H, A))

    # ---------- 2. Composicao ----------
    print("\n2. Composicao: A = rotacao 30, B = escala (1.4, 0.6)")
    A = R30
    B = [[1.4, 0.0], [0.0, 0.6]]
    passo1 = transforma(img, W, H, A)
    seq = transforma(passo1, W, H, B)          # uma de cada vez
    BA = produto(B, A)                         # primeiro A, depois B
    AB = produto(A, B)                         # primeiro B, depois A
    mostra("BA", BA)
    mostra("AB", AB)
    prod = transforma(img, W, H, BA)
    outra = transforma(img, W, H, AB)
    salva("comp_A", passo1)
    salva("comp_seq", seq)
    salva("comp_BA", prod)
    salva("comp_AB", outra)
    n, m, t = diferenca(seq, prod)
    print(f"  sequencial x BA: {n} de {t} pixels diferentes "
          f"({100*n/t:.1f}%), diferenca media {m:.2f}")
    n, m, t = diferenca(prod, outra)
    print(f"  BA x AB:         {n} de {t} pixels diferentes "
          f"({100*n/t:.1f}%), diferenca media {m:.2f}")

    # ---------- 3. Inversa ----------
    print("\n3. Inversa: aplica A e depois A^-1")
    for nome, A in [("rotacao30", R30), ("cisalhamento", Hc),
                    ("encolhe", [[0.5, 0.0], [0.0, 0.5]])]:
        ida = transforma(img, W, H, A)
        volta = transforma(ida, W, H, inversa(A))
        salva(f"inv_{nome}", volta)
        n, m, t = diferenca(img, volta)
        print(f"  {nome:13s}: {n} de {t} pixels diferentes "
              f"({100*n/t:.1f}%), diferenca media {m:.2f}")

    # ---------- 4. Determinante e area ----------
    print("\n4. Determinante: area de um quadrado branco transformado")
    branco = [[255] * W for _ in range(H)]
    for nome, A in [("M1", [[0.6, 0.2], [0.1, 0.5]]),
                    ("M2 (reflexao)", [[-0.7, 0.0], [0.0, 0.7]]),
                    ("M3", [[0.6, -0.3], [0.3, 0.6]])]:
        out = transforma(branco, W, H, A)
        area = sum(v == 255 for linha in out for v in linha) / (W * H)
        print(f"  {nome:14s} det = {determinante(A):+.4f}  "
              f"area relativa medida = {area:.4f}")
    salva("det_M2", transforma(img, W, H, [[-0.7, 0.0], [0.0, 0.7]]))
    salva("det_M1", transforma(img, W, H, [[0.6, 0.2], [0.1, 0.5]]))
    r = subprocess.run([sys.executable, "transforma.py", entrada,
                        "imagens/nao_deve_existir.pgm", "1", "2", "0.5", "1"],
                       capture_output=True, text=True)
    print(f"  M4 = [[1, 2], [0.5, 1]]: saida '{r.stdout.strip()}', "
          f"codigo {r.returncode}")

    # ---------- Testes de sanidade ----------
    print("\nTestes de sanidade")
    R90 = [[0.0, -1.0], [1.0, 0.0]]
    x = img
    for _ in range(4):
        x = transforma(x, W, H, R90)
    print(f"  R90 quatro vezes == original? {x == img}")
    I = [[1.0, 0.0], [0.0, 1.0]]
    print(f"  A = I nao altera?             {transforma(img, W, H, I) == img}")

    for nome, A in [("R30", R30), ("S", S), ("F", F), ("H", Hc),
                    ("M1", [[0.6, 0.2], [0.1, 0.5]])]:
        P = produto(A, inversa(A))
        erro = max(abs(P[i][j] - I[i][j]) for i in range(2) for j in range(2))
        print(f"  {nome:3s}: A A^-1 = I com erro maximo {erro:.1e}   "
              f"det = {determinante(A):+.6f}")


if __name__ == "__main__":
    main()
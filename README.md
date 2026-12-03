Projeto Opcional - Transformacoes Lineares em Imagens
Fundamentos de Algebra Linear - Grupo 9
MARÍLIA SOFIA DE FRANCA SILVA - msfs2@cin.ufpe.br

COMO RODAR (Python 3, sem bibliotecas externas)

    python transforma.py entrada.pgm saida.pgm a11 a12 a21 a22

Exemplos:
    python transforma.py imagens/morango.pgm rot90.pgm 0 -1 1 0      (rotacao de 90 graus)
    python transforma.py imagens/morango.pgm espelho.pgm -1 0 0 1    (reflexao no eixo y)
    python transforma.py imagens/morango.pgm cis.pgm 1 0.5 0 1       (cisalhamento k = 0.5)

Se det A = 0 (|det| < 1e-9), imprime SINGULAR, sai com codigo 2 e nao grava a imagem.

ARQUIVOS
    transforma.py       o programa (produto, inversa e determinante escritos a mao)
    experimentos.py     roda as tarefas 1 a 4 e os testes de sanidade:
                            python experimentos.py imagens/morango.pgm
    converter.py        script fornecido: converte uma foto para PGM P2
    relatorio/          relatorio.tex e relatorio.pdf
    imagens/            morango.jpg (foto original), imagens .pgm usadas e geradas;
                        as copias .png servem
                        apenas para incluir as figuras no LaTeX

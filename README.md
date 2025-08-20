# Problema da Mochila 0-1 - Programação Dinâmica

Este repositório contém uma implementação em Python do **Problema da Mochila 0-1** utilizando **programação dinâmica**. O objetivo é selecionar itens eletrônicos para uma mochila com capacidade limitada, de forma a maximizar o valor total dos itens.

## Arquivo Principal

- `main.py`: Contém a implementação do algoritmo de programação dinâmica, reconstrução da solução ótima e visualização gráfica da distribuição dos itens.

## Descrição do Problema

O problema da mochila 0-1 consiste em selecionar itens com **peso e valor** conhecidos para uma mochila de capacidade limitada, de modo a maximizar o valor total sem exceder a capacidade. Cada item pode ser **selecionado (1)** ou **não selecionado (0)**.

No exemplo fornecido, os itens considerados são:

| Item       | Valor (R$) | Peso (kg) |
|------------|------------|-----------|
| Notebook   | 3000       | 3.0       |
| Smartphone | 1500       | 1.0       |
| Tablet     | 2000       | 2.0       |
| Câmera     | 2500       | 2.0       |
| Fones      | 500        | 0.5       |
| Relógio    | 700        | 0.3       |
| Livro      | 300        | 0.8       |

A capacidade máxima da mochila é de **5 kg**.

## Funcionalidades

- Implementação do algoritmo de programação dinâmica para o problema da mochila 0-1.
- Reconstrução dos itens selecionados e não selecionados.
- Cálculo de métricas:
  - Valor total dos itens selecionados.
  - Peso total utilizado.
  - Eficiência (valor/peso).
- Visualização gráfica da distribuição dos itens utilizando cores diferenciadas para itens selecionados (azul) e não selecionados (vermelho).

## Requisitos

- Python 3.8 ou superior
- Bibliotecas Python:
  - `matplotlib`

Você pode instalar a biblioteca necessária com:

```bash
pip install matplotlib
````

## Executando o Código

Para executar o algoritmo e visualizar os resultados:

```bash
python main.py
```

O script exibirá no terminal os itens selecionados, os não selecionados, o valor total, o peso total e a eficiência. Também será gerado um **gráfico de barras** mostrando a distribuição dos itens na mochila.

## Referências

* MARTELLO, S.; TOTH, P. *Knapsack Problems: Algorithms and Computer Implementations*. John Wiley & Sons, 1990.
* CORMEN, T. H.; LEISERSON, C. E.; RIVEST, R. L.; STEIN, C. *Introduction to Algorithms*. MIT Press, 2009.
* KLEINBERG, J.; TARDOS, É. *Algorithm Design*. Pearson, 2005.
* SEDGEWICK, R.; WAYNE, K. *Algorithms*. Addison-Wesley, 2011.

```


# Resolução de Sistemas Lineares - Método de Gauss

Este projeto implementa um resolvedor de sistemas lineares utilizando o **Método de Eliminação de Gauss** com pivotamento parcial, desenvolvido em Python.

## 🚀 Funcionalidades

- **Escalonamento Manual**: Implementação da lógica de eliminação sem o uso de funções prontas de álgebra linear.
- **Pivotamento Parcial**: Seleção do maior elemento da coluna para garantir maior precisão numérica e evitar divisões por zero.
- **Classificação Automática**: Identifica o tipo de sistema com base no Teorema de Rouché-Capelli:
  - **SPD**: Sistema Possível e Determinado (Solução Única).
  - **SPI**: Sistema Possível e Indeterminado (Infinitas Soluções).
  - **SI**: Sistema Impossível (Sem Solução).
- **Substituição Regressiva**: Calcula os valores das variáveis para sistemas do tipo SPD.

## 🛠️ Como usar

1. Certifique-se de ter o Python e a biblioteca `numpy` instalados.
2. Execute o arquivo principal:
   ```bash
   python main.py
   ```
3. Siga as instruções no terminal:
   - Digite o número de variáveis.
   - Digite o número de equações.
   - Insira os coeficientes de cada linha da matriz $A$ separados por espaço.
   - Insira os termos independentes (vetor $b$) separados por espaço.

## 📚 Conceitos Matemáticos Utilizados

### Eliminação de Gauss
O processo transforma a matriz ampliada $[A|b]$ em uma matriz triangular superior. Isso é feito através de operações elementares nas linhas:
1. Troca de duas linhas.
2. Multiplicação de uma linha por um escalar não nulo.
3. Soma de uma linha com o múltiplo de outra.

### Classificação por Postos
O programa calcula o posto (número de linhas não nulas após o escalonamento) da matriz de coeficientes ($p(A)$) e da matriz ampliada ($p(Am)$):
- Se $p(A) < p(Am) \implies$ **SI**
- Se $p(A) = p(Am) = n \implies$ **SPD** (onde $n$ é o número de variáveis)
- Se $p(A) = p(Am) < n \implies$ **SPI**

## 📂 Estrutura do Arquivo

- `main.py`: Código fonte principal com a lógica de escalonamento, classificação e interface de usuário.

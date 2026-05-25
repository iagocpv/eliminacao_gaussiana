import numpy as np

def imprimir_matriz(matriz, titulo="Matriz"):
    print(f"\n{titulo}:")
    for linha in matriz:
        print("  [" + "  ".join(f"{val:8.2f}" for val in linha) + "]")

def eliminacao_gauss(A_original, b_original):
    # n é o número de variáveis
    n = len(b_original)
    
    matriz = np.hstack((A_original.astype(float), b_original.reshape(-1, 1).astype(float)))
    rows, cols = matriz.shape
    
    print("\n--- Iniciando Escalonamento ---")
    
    # Percorrer cada coluna do pivô
    pivo_row = 0
    for j in range(cols - 1): # cols - 1 porque a última é o termo independente
        if pivo_row >= rows:
            break
            
        # 1. Pivotamento parcial: Encontrar a linha com o maior elemento absoluto na coluna atual
        max_row = pivo_row + np.argmax(np.abs(matriz[pivo_row:, j]))
        
        # Se o valor for muito pequeno, ignorar esta coluna (pode ser SPI ou SI)
        if abs(matriz[max_row, j]) < 1e-10:
            continue
            
        # Trocar linhas
        if max_row != pivo_row:
            matriz[[pivo_row, max_row]] = matriz[[max_row, pivo_row]]
            print(f"Troca de linha L{pivo_row+1} <-> L{max_row+1}")
            
        # 2. Zerar os elementos abaixo do pivô
        for i in range(pivo_row + 1, rows):
            fator = matriz[i, j] / matriz[pivo_row, j]
            matriz[i] = matriz[i] - fator * matriz[pivo_row]
            
        pivo_row += 1
        imprimir_matriz(matriz, f"Matriz após escalonar coluna {j+1}")
    return matriz

def classificar_e_resolver(matriz_escalonada, num_variaveis):
    rows, cols = matriz_escalonada.shape
    termos_independentes_col = cols - 1
    
    # Posto da matriz A (coeficientes)
    posto_A = 0
    for i in range(rows):
        # Se houver algum elemento não nulo nos coeficientes dessa linha
        if any(abs(matriz_escalonada[i, :termos_independentes_col]) > 1e-10):
            posto_A += 1
            
    # Posto da matriz ampliada
    posto_Am = 0
    for i in range(rows):
        if any(abs(matriz_escalonada[i, :]) > 1e-10):
            posto_Am += 1
            
    print("\n--- Classificação do Sistema ---")
    print(f"Posto de A: {posto_A}")
    print(f"Posto da Ampliada: {posto_Am}")
    print(f"Número de variáveis: {num_variaveis}")
    
    if posto_A < posto_Am:
        return "SI", None
    elif posto_A < num_variaveis:
        return "SPI", None
    else:
        x = np.zeros(num_variaveis)
        for i in range(num_variaveis - 1, -1, -1):
            soma = sum(matriz_escalonada[i, j] * x[j] for j in range(i + 1, num_variaveis))
            x[i] = (matriz_escalonada[i, termos_independentes_col] - soma) / matriz_escalonada[i, i]
        return "SPD", x

def main():
    print("--- Resolução de Sistemas Lineares: Método de Gauss ---")
    
    try:
        n = int(input("Digite o número de variáveis: "))
        m = int(input("Digite o número de equações: "))
        
        A = []
        print(f"Digite os coeficientes da matriz A ({m}x{n}):")
        for i in range(m):
            linha = list(map(float, input(f"Linha {i+1} (separada por espaços): ").split()))
            if len(linha) != n:
                print(f"Erro: A linha deve ter {n} elementos.")
                return
            A.append(linha)
            
        b = list(map(float, input(f"Digite os termos independentes (vetor b, {m} elementos): ").split()))
        if len(b) != m:
            print(f"Erro: O vetor b deve ter {m} elementos.")
            return
            
        A = np.array(A)
        b = np.array(b)
        
        matriz_escalonada = eliminacao_gauss(A, b)
        tipo, solucao = classificar_e_resolver(matriz_escalonada, n)
        
        if tipo == "SPD":
            print("\nResultado: Sistema Possível e Determinado (SPD)")
            print("Solução única encontrada:")
            for i in range(n):
                print(f"  x{i+1} = {solucao[i]:.4f}")
        elif tipo == "SPI":
            print("\nResultado: Sistema Possível e Indeterminado (SPI)")
            print("O sistema possui infinitas soluções.")
        else:
            print("\nResultado: Sistema Impossível (SI)")
            print("O sistema não possui solução.")
            
    except ValueError:
        print("Erro: Entrada inválida. Certifique-se de digitar números corretamente.")

if __name__ == "__main__":
    main()
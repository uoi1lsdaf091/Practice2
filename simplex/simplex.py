def simplex_method(c, A, b):
    try:
        n = len(c)
        m = len(b)
        tableau = [[0] * (n + m + 1) for _ in range(m + 1)]
        
        for i in range(m):
            for j in range(n):
                tableau[i][j] = A[i][j]
            tableau[i][n + i] = 1
            tableau[i][-1] = b[i]
        for j in range(n):
            tableau[m][j] = -c[j]
            
        while any(tableau[m][j] < 0 for j in range(n)):
            pivot_col = min(range(n), key=lambda j: tableau[m][j] if tableau[m][j] < 0 else float('inf'))
            ratios = [tableau[i][-1] / tableau[i][pivot_col] if tableau[i][pivot_col] > 0 else float('inf') for i in range(m)]
            pivot_row = min(range(m), key=lambda i: ratios[i])
            
            if ratios[pivot_row] == float('inf'):
                raise ValueError("No feasible solution")
                
            pivot = tableau[pivot_row][pivot_col]
            for j in range(n + m + 1):
                tableau[pivot_row][j] /= pivot
            for i in range(m + 1):
                if i != pivot_row:
                    factor = tableau[i][pivot_col]
                    for j in range(n + m + 1):
                        tableau[i][j] -= factor * tableau[pivot_row][j]
                        
        solution = [0] * n
        for j in range(n):
            col = [tableau[i][j] for i in range(m)]
            if col.count(1) == 1 and col.count(0) == m - 1:
                row = col.index(1)
                solution[j] = tableau[row][-1]
        return solution
    except Exception as e:
        raise ValueError(f"Simplex method error: {str(e)}")
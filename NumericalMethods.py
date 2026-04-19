import numpy as np

def check_diagonal_dominance(A):
    diag = np.abs(np.diag(A))
    off_diag_sum = np.sum(np.abs(A), axis=1) - diag
    if np.all(diag > off_diag_sum):
        print("Check: Matrix is strictly diagonally dominant. Convergence is guaranteed.")
    else:
        print("Warning: Matrix is NOT strictly diagonally dominant. Methods may not converge.")

def jacobi(A, b, tol=1e-6, max_iter=100):
    n = len(b)
    x = np.zeros(n, dtype=np.float64)
    x_new = np.zeros(n, dtype=np.float64)
    
    for k in range(max_iter):
        for i in range(n):
            s = sum(A[i][j] * x[j] for j in range(n) if i != j)
            x_new[i] = (b[i] - s) / A[i][i]
            
        if np.linalg.norm(x_new - x, ord=np.inf) < tol:
            return x_new, k + 1
        
        x = x_new.copy()
        
    return x, max_iter

def gauss_seidel(A, b, tol=1e-6, max_iter=100):
    n = len(b)
    x = np.zeros(n, dtype=np.float64)
    
    for k in range(max_iter):
        x_old = x.copy()
        for i in range(n):
            s1 = sum(A[i][j] * x[j] for j in range(i))
            s2 = sum(A[i][j] * x_old[j] for j in range(i + 1, n))
            
            x[i] = (b[i] - s1 - s2) / A[i][i]
            
        if np.linalg.norm(x - x_old, ord=np.inf) < tol:
            return x, k + 1
            
    return x, max_iter

def sor(A, b, omega=1.25, tol=1e-6, max_iter=100):
    n = len(b)
    x = np.zeros(n, dtype=np.float64)
    
    for k in range(max_iter):
        x_old = x.copy()
        for i in range(n):
            s1 = sum(A[i][j] * x[j] for j in range(i))
            s2 = sum(A[i][j] * x_old[j] for j in range(i + 1, n))
            
            # The SOR update formula
            x[i] = (1 - omega) * x_old[i] + (omega / A[i][i]) * (b[i] - s1 - s2)
            
        if np.linalg.norm(x - x_old, ord=np.inf) < tol:
            return x, k + 1
            
    return x, max_iter

if __name__ == "__main__":
    A = np.array([[ 4.0, -1.0,  1.0],
                  [ 4.0, -8.0,  1.0],
                  [-2.0,  1.0,  5.0]])
    
    b = np.array([7.0, -21.0, 15.0])
    
    print("--- Running Checks ---")
    check_diagonal_dominance(A)
    print("-" * 22)
    
    ans_jacobi, iter_jacobi = jacobi(A, b, tol=1e-6, max_iter=100)
    print(f"\nJacobi Method:\nSolution: {ans_jacobi}\nIterations: {iter_jacobi}")
    
    ans_gs, iter_gs = gauss_seidel(A, b, tol=1e-6, max_iter=100)
    print(f"\nGauss-Seidel Method:\nSolution: {ans_gs}\nIterations: {iter_gs}")

    ans_sor, iter_sor = sor(A, b, omega=1.25, tol=1e-6, max_iter=100)
    print(f"\nSOR Method (ω=1.25):\nSolution: {ans_sor}\nIterations: {iter_sor}")
def shooting_method(a, b, ya, yb, n):
    try:
        h = (b - a) / n
        x = [a + i * h for i in range(n + 1)]
        y = [ya] * (n + 1)
        
        for i in range(n):
            y[i + 1] = y[i] + h * (y[i] - x[i])
        
        if abs(y[-1] - yb) > 0.01:
            print("Warning: Shooting method did not converge, returning approximate solution")
        return y
    except Exception as e:
        raise ValueError(f"Shooting method error: {str(e)}")
def equipment_replacement(costs):
    try:
        n = len(costs)
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            for j in range(i):
                dp[i] = min(dp[i], dp[j] + costs[i - j - 1])
        return dp[n]
    except Exception as e:
        raise ValueError(f"Equipment replacement error: {str(e)}")
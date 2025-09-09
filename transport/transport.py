def transport_problem(costs, supply, demand):
    try:
        if sum(supply) != sum(demand):
            raise ValueError("Supply and demand must be equal")
        
        m, n = len(costs), len(costs[0])
        result = [[0] * n for _ in range(m)]
        i, j = 0, 0
        supply_left = supply.copy()
        demand_left = demand.copy()
        
        while i < m and j < n:
            amount = min(supply_left[i], demand_left[j])
            result[i][j] = amount
            supply_left[i] -= amount
            demand_left[j] -= amount
            if supply_left[i] == 0:
                i += 1
            if demand_left[j] == 0:
                j += 1
                
        return result
    except Exception as e:
        raise ValueError(f"Transport problem error: {str(e)}")
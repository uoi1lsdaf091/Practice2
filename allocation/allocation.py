def allocate_funds(funds, returns):
    try:
        if len(funds) != len(returns):
            raise ValueError("Funds and returns arrays must have equal length")
        
        total_funds = sum(funds)
        allocations = [f * r for f, r in zip(funds, returns)]
        total_return = sum(allocations)
        return [a / total_return * total_funds for a in allocations]
    except Exception as e:
        raise ValueError(f"Allocation error: {str(e)}")
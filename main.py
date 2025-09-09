import sys
from simplex.simplex import simplex_method
from transport.transport import transport_problem
from shooting.shooting import shooting_method
from allocation.allocation import allocate_funds
from equipment.equipment import equipment_replacement
from maxflow.maxflow import max_flow
from queuing.queuing import queuing_system
from tests.test_all import run_tests

def main():
    try:
        print("Starting project for practice...")
        
        print("\nRunning tests...")
        run_tests()
        
        print("\nSolving simplex method...")
        c = [3, 2]
        A = [[1, 1], [2, 1]]
        b = [4, 5]
        result = simplex_method(c, A, b)
        print(f"Simplex result: {result}")
        
        print("\nSolving transport problem...")
        supply = [20, 30, 25]
        demand = [30, 20, 25]
        costs = [[4, 6, 8], [5, 3, 7], [6, 2, 4]]
        transport_result = transport_problem(costs, supply, demand)
        print(f"Transport result: {transport_result}")
        
        print("\nSolving shooting method...")
        shooting_result = shooting_method(0, 1, 0, 1, 10)
        print(f"Shooting result: {shooting_result}")
        
        print("\nSolving allocation problem...")
        funds = [100, 200, 150]
        returns = [0.1, 0.15, 0.12]
        allocation_result = allocate_funds(funds, returns)
        print(f"Allocation result: {allocation_result}")
        
        print("\nSolving equipment replacement...")
        costs = [100, 80, 60, 50]
        equipment_result = equipment_replacement(costs)
        print(f"Equipment replacement result: {equipment_result}")
        
        print("\nSolving max flow...")
        graph = [[0, 10, 10, 0], [0, 0, 4, 8], [0, 0, 0, 10], [0, 0, 0, 0]]
        max_flow_result = max_flow(graph, 0, 3)
        print(f"Max flow result: {max_flow_result}")
        
        print("\nSolving queuing system...")
        queuing_result = queuing_system(2, 3, 100)
        print(f"Queuing result: {queuing_result}")
        
    except Exception as e:
        print(f"Error occurred: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
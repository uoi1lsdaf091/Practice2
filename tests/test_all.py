import unittest
from simplex.simplex import simplex_method
from transport.transport import transport_problem
from shooting.shooting import shooting_method
from allocation.allocation import allocate_funds
from equipment.equipment import equipment_replacement
from maxflow.maxflow import max_flow
from queuing.queuing import queuing_system

class TestPractice(unittest.TestCase):
    def test_simplex(self):
        c = [3, 2]
        A = [[1, 1], [2, 1]]
        b = [4, 5]
        result = simplex_method(c, A, b)
        self.assertEqual(len(result), len(c))
        
    def test_transport(self):
        supply = [20, 30, 25]
        demand = [30, 20, 25]
        costs = [[4, 6, 8], [5, 3, 7], [6, 2, 4]]
        result = transport_problem(costs, supply, demand)
        self.assertEqual(len(result), len(costs))
        
    def test_shooting(self):
        result = shooting_method(0, 1, 0, 1, 10)
        self.assertEqual(len(result), 11)
        
    def test_allocation(self):
        funds = [100, 200, 150]
        returns = [0.1, 0.15, 0.12]
        result = allocate_funds(funds, returns)
        self.assertEqual(len(result), len(funds))
        
    def test_equipment(self):
        costs = [100, 80, 60, 50]
        result = equipment_replacement(costs)
        self.assertGreaterEqual(result, min(costs))
        
    def test_max_flow(self):
        graph = [[0, 10, 10, 0], [0, 0, 4, 8], [0, 0, 0, 10], [0, 0, 0, 0]]
        result = max_flow(graph, 0, 3)
        self.assertGreaterEqual(result, 0)
        
    def test_queuing(self):
        result = queuing_system(2, 3, 100)
        self.assertIn("queue_length", result)
        self.assertIn("wait_time", result)

def run_tests():
    unittest.main(argv=[''], exit=False)
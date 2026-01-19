from dimod import ExactSolver

Q = {
    ('x_0_0','x_0_0'): -1,
    ('x_0_1','x_0_1'): -1,
    ('x_0_0','x_0_1'): 10
}

solver = ExactSolver()
response = solver.sample_qubo(Q)

print(response.first)

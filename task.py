import itertools

letters = 'S E N D M O R Y'.split()
digits = '0123456789'

solutions = []

for perm in itertools.permutations(digits, len(letters)):
    assign = dict(zip(letters, perm))
    
    if assign['S'] == '0' or assign['M'] == '0':
        continue

    S = int(assign['S'])
    E = int(assign['E'])
    N = int(assign['N'])
    D = int(assign['D'])
    M = int(assign['M'])
    O = int(assign['O'])
    R = int(assign['R'])
    Y = int(assign['Y'])

    SEND = 1000*S + 100*E + 10*N + D
    MORE = 1000*M + 100*O + 10*R + E
    MONEY = 10000*M + 1000*O + 100*N + 10*E + Y

    if SEND + MORE == MONEY:
        solutions.append((assign, SEND, MORE, MONEY))

# print results
print("Number of solutions found:", len(solutions))
for assign, SEND, MORE, MONEY in solutions:
    print("Mapping:", assign)
    print(f"{SEND} + {MORE} = {MONEY}")

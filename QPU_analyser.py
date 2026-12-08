# How to use: python QPU_analyser.py program.txt

import sys

CLASSICAL = 0
CLIFFORD = 1
QUANTUM = 2
NAMES = ["CLASSICAL", "CLIFFORD", "QUANTUM"]

CLASSICAL_GATES = ["x", "cx", "swap"]
CLIFFORD_GATES = ["h", "s", "sdg", "z", "y", "cz"]
QUANTUM_GATES = ["t", "tdg", "rx", "ry", "rz", "ccx"]


def analyse(filename):
    level = CLASSICAL
    with open(filename) as f:
        for number, line in enumerate(f, start=1):
            line = line.split("#")[0].strip() 
            if line == "" or "=" in line:
                continue
            gate = line.split()[0] 

            if gate in CLASSICAL_GATES:
                new = CLASSICAL
            elif gate in CLIFFORD_GATES:
                new = CLIFFORD
            elif gate in QUANTUM_GATES:
                new = QUANTUM
            else:
                continue                       

            if new > level:                     
                print(f"line {number}: '{line}' raises level to {NAMES[new]}")
                level = new

    return level


level = analyse(sys.argv[1])
print("Result:", NAMES[level])
if level == QUANTUM:
    print("-> needs a QPU")
else:
    print("-> can be simulated on a CPU")
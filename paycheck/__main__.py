import sys
from paycheck.calculator import brut_to_net

if __name__ == "__main__":
    brut = float(sys.argv[1])
    print("net:", brut_to_net(brut))


from pathlib import Path
from typing import Dict

from parser.parser import parseString

# r o y b v
colors : Dict[str, int] = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

total_colors = 6

def calculateDist(pattern: str):
    curr_pos = 0
    sum = 0 

    for c in pattern:
        next_pos = colors[c]
        if curr_pos == next_pos:
            sum += total_colors

        elif curr_pos > next_pos:
            sum += (total_colors - curr_pos + next_pos)

        else:
            sum += (next_pos - curr_pos)

        curr_pos = next_pos

    print(sum)


def rearrangePattern(pattern: str):
    lst = ['r', 'v', 'b', 'g', 'y', 'o']
    store : Dict[str, int] = {}

    for c in pattern:
        if c not in store:
            store[c] = 0

        store[c] += 1
    
    rearranged = []
    for key in lst:
        if key in store:
            rearranged.append(key * store[key])
    return "".join(rearranged)


def main() -> None:
    input_path = Path(__file__).resolve().with_name("2.txt")
    s = parseString(str(input_path))
    new_pat = rearrangePattern(s)
    print(new_pat)
    calculateDist(new_pat)
    

if __name__ == "__main__":
    main()


from pathlib import Path
from typing import Dict, List
from parser import parser

def least_freq(ids: List[int]) -> None:
    id_to_freq : Dict[int, int] = {}

    for id in ids:
        if id not in id_to_freq:
            id_to_freq[id] = 0

        id_to_freq[id] += 1

    top_3 = []

    for k, v in id_to_freq.items():
        if len(top_3) < 3:
            top_3.append(k)
        else:
            if v < id_to_freq.get(top_3[2], 0):
                top_3[2] = k

        # swap operation, back of array should be smallest
        if len(top_3) > 1:
            for i in range(len(top_3) - 1, 0, -1):
                if id_to_freq.get(top_3[i], 0) < id_to_freq.get(top_3[i-1], 0):
                    tmp = top_3[i]
                    top_3[i] = top_3[i-1]
                    top_3[i-1] = tmp

    ans = top_3[0] * top_3[1] * top_3[2]
    print(ans)


def most_freq(ids: List[int]) -> None:
    id_to_freq : Dict[int, int] = {}

    for id in ids:
        if id not in id_to_freq:
            id_to_freq[id] = 0

        id_to_freq[id] += 1

    top_3 = []

    for k, v in id_to_freq.items():
        if len(top_3) < 3:
            top_3.append(k)
        else:
            if v > id_to_freq.get(top_3[2], 0):
                top_3[2] = k

        # swap operation, back of array should be smallest
        if len(top_3) > 1:
            for i in range(len(top_3) - 1, 0, -1):
                if id_to_freq.get(top_3[i], 0) > id_to_freq.get(top_3[i-1], 0):
                    tmp = top_3[i]
                    top_3[i] = top_3[i-1]
                    top_3[i-1] = tmp

    ans = top_3[0] * top_3[1] * top_3[2]
    print(ans)


def main() -> None:
    input_path = Path(__file__).resolve().with_name("1a.txt")
    ids = parser.parseNumList(str(input_path))

    least_freq(ids)
    

if __name__ == "__main__":
    main()

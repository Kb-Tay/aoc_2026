

from typing import List


def parseNumList(filepath: str) -> List[int]:
    lst = []

    with open(filepath, 'r') as f:
        for line in f:
            lst.append(int(line))

    return lst


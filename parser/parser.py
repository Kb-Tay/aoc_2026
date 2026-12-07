

from typing import List


def parseNumList(filepath: str) -> List[int]:
    lst = []

    with open(filepath, 'r') as f:
        for line in f:
            lst.append(int(line))

    return lst

def parseString(filepath: str) -> str:
    with open(filepath, encoding="utf-8") as f:
        return f.read().rstrip("\r\n")


def parseGrid(filepath: str) -> List[str]:
    with open(filepath, encoding="utf-8") as f:
        return f.read().splitlines()

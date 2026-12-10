import sys


def find_apartment(k1, m, k2, p2, n2):
    if n2 > m:
        return -1, -1

    known_floor = (p2 - 1) * m + n2
    lower = (k2 + known_floor - 1) // known_floor

    if known_floor == 1:
        upper = max(k1, lower)
    else:
        upper = (k2 - 1) // (known_floor - 1)

    if lower > upper:
        return -1, -1

    entrances = set()
    floors = set()

    for apartments_per_floor in range(lower, upper + 1):
        floor_index = (k1 - 1) // apartments_per_floor
        entrances.add(floor_index // m + 1)
        floors.add(floor_index % m + 1)

        if len(entrances) > 1 and len(floors) > 1:
            break

    p1 = next(iter(entrances)) if len(entrances) == 1 else 0
    n1 = next(iter(floors)) if len(floors) == 1 else 0
    return p1, n1


if __name__ == "__main__":
    k1, m, k2, p2, n2 = map(int, sys.stdin.buffer.read().split())
    p1, n1 = find_apartment(k1, m, k2, p2, n2)
    print(p1, n1)

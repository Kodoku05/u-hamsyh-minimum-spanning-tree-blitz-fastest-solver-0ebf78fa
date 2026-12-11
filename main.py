import os
from operator import itemgetter


def mst(data):
    values = iter(map(int, data.split()))
    n = next(values)
    m = next(values)
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    edges = [(w, u, v) for u, v, w in zip(values, values, values) if u != v]
    edges.sort(key=itemgetter(0))
    parent = [-1] * n
    needed = n - 1
    total = 0
    for w, u, v in edges:
        while parent[u] >= 0:
            p = parent[u]
            if parent[p] >= 0:
                parent[u] = parent[p]
            u = parent[u]
        while parent[v] >= 0:
            p = parent[v]
            if parent[p] >= 0:
                parent[v] = parent[p]
            v = parent[v]
        if u != v:
            if parent[u] > parent[v]:
                u, v = v, u
            parent[u] += parent[v]
            parent[v] = u
            total += w
            needed -= 1
            if needed == 0:
                return total
    return -1


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as source:
        answer = mst(source.read())
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as target:
        target.write(str(answer) + '\n')


if __name__ == '__main__':
    main()

import os
from operator import itemgetter

def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(os.path.join(input_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    n, m = data[0], data[1]
    total = 0
    taken = 0
    if m >= n - 1:
        it = iter(data[2:])
        edges = sorted(zip(it, it, it), key=itemgetter(2))
        parent = list(range(n))
        size = [1] * n
        need = n - 1
        for u, v, w in edges:
            x = u
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            y = v
            while parent[y] != y:
                parent[y] = parent[parent[y]]
                y = parent[y]
            if x != y:
                if size[x] < size[y]:
                    x, y = y, x
                parent[y] = x
                size[x] += size[y]
                total += w
                taken += 1
                if taken == need:
                    break

    answer = total if taken == n - 1 else -1
    with open(os.path.join(output_dir, name[:-2] + "out"), "w") as f:
        f.write(str(answer) + "\n")


main()

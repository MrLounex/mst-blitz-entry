"""Minimum Spanning Tree Blitz entry: fast exact Kruskal solver.

Reads /input/input.txt ("n m" then m lines "u v w", 0-based endpoints,
positive integer weights, self-loops and parallel edges allowed) and writes
one integer to /output/output.txt: the exact MST total weight, or -1 when
the graph is disconnected.
"""
import os


def main():
    in_path = os.environ.get("INPUT_FILE", "/input/input.txt")
    out_path = os.environ.get("OUTPUT_FILE", "/output/output.txt")
    with open(in_path, "rb") as f:
        data = list(map(int, f.read().split()))
    if len(data) < 2:
        ans = -1
    else:
        n, m = data[0], data[1]
        if n <= 1:
            ans = 0
        else:
            # Build (weight, u, v) edges, dropping self-loops up front.
            edges = []
            append = edges.append
            vals = data[2:2 + 3 * m]
            for i in range(0, len(vals) - 2, 3):
                u = vals[i]
                v = vals[i + 1]
                if u != v:
                    append((vals[i + 2], u, v))
            edges.sort()
            parent = list(range(n))
            size = [1] * n
            total = 0
            taken = 0
            need = n - 1
            for w, u, v in edges:
                # Find with path halving.
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += w
                    taken += 1
                    if taken == need:
                        break
            ans = total if taken == need else -1
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(str(ans))


if __name__ == "__main__":
    main()

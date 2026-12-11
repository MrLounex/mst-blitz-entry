"""Minimum Spanning Tree Blitz entry: fast exact Kruskal solver.

Per the bounty rules the program runs once per test: it reads the single
graph file in /input (<id>.in: "n m" then m lines "u v w", vertices
0..n-1, 0 <= w < 2^62, loops and parallel edges allowed) and writes one
line to /output/<id>.out: the exact MST total weight, or -1 when the
graph is disconnected (one vertex answers 0). Kruskal + union-find
(path halving, union by size), early stop at n-1 taken edges; the sort
dominates, so even the densest hidden test (~78k edges) finishes far
inside its ~1s cap. INPUT_FILE/OUTPUT_FILE env overrides exist only so
the same code can be tested locally.
"""
import os


def resolve_paths():
    in_path = os.environ.get("INPUT_FILE")
    out_path = os.environ.get("OUTPUT_FILE")
    if in_path and out_path:
        return in_path, out_path
    names = sorted(os.listdir("/input"))
    name = names[0]
    stem = name[:-3] if name.endswith(".in") else name
    return "/input/" + name, "/output/" + stem + ".out"


def main():
    in_path, out_path = resolve_paths()
    with open(in_path, "rb") as f:
        data = list(map(int, f.read().split()))
    if len(data) < 2:
        ans = -1
    else:
        n, m = data[0], data[1]
        if n <= 1:
            ans = 0
        else:
            # Build (weight, u, v) edges, dropping loops up front.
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
            # Fewer than n-1 taken edges means the graph is disconnected.
            ans = total if taken == need else -1
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()

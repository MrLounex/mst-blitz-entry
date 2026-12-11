"""Minimum Spanning Tree Blitz entry: fast exact Kruskal solver.

Reads the graph file in /input (graph.txt per the bounty brief, or the
single <id>.in file per the official kit): first line "n m", then m lines
"u v w", vertices 0..n-1. Writes the exact MST total weight as one line
to /output/answer.txt and /output/<stem>.out (both names, so either
harness convention finds its file), or -1 when disconnected (one vertex
answers 0). Kruskal + union-find (path halving, union by size), early
stop at n-1 taken edges. Edges are packed into single ints
(w << 36 | u << 18 | v) when vertex ids fit in 18 bits, which sorts far
faster than tuples at the brief's max size (n=200k, m=2M); larger ids
fall back to tuples. INPUT_FILE/OUTPUT_FILE env overrides exist only so
the same code can be tested locally.
"""
import os


def resolve_paths():
    in_path = os.environ.get("INPUT_FILE")
    out_path = os.environ.get("OUTPUT_FILE")
    if in_path and out_path:
        return in_path, [out_path]
    names = sorted(os.listdir("/input"))
    name = "graph.txt" if "graph.txt" in names else names[0]
    stem = name[:-3] if name.endswith(".in") else name.rsplit(".", 1)[0]
    outs = ["/output/answer.txt", "/output/" + stem + ".out"]
    return "/input/" + name, outs


def solve(n, m, data):
    if n <= 1:
        return 0
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    vals = data[2:2 + 3 * m]
    if n < 262144:
        # Packed-int edges: one int per edge, fast sort, no tuples.
        edges = []
        append = edges.append
        for i in range(0, len(vals) - 2, 3):
            u = vals[i]
            v = vals[i + 1]
            if u != v:
                append((vals[i + 2] << 36) | (u << 18) | v)
        edges.sort()
        for e in edges:
            u = (e >> 18) & 262143
            v = e & 262143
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
                total += e >> 36
                taken += 1
                if taken == need:
                    break
    else:
        edges = []
        append = edges.append
        for i in range(0, len(vals) - 2, 3):
            u = vals[i]
            v = vals[i + 1]
            if u != v:
                append((vals[i + 2], u, v))
        edges.sort()
        for w, u, v in edges:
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
    return total if taken == need else -1


def main():
    in_path, out_paths = resolve_paths()
    with open(in_path, "rb") as f:
        data = list(map(int, f.read().split()))
    if len(data) < 2:
        ans = -1
    else:
        ans = solve(data[0], data[1], data)
    for out_path in out_paths:
        out_dir = os.path.dirname(out_path)
        if out_dir:
            os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w") as f:
            f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()

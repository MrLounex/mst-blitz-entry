"""MST Blitz solver, rebuilt after the transcript check rejected the
first submission: same exact Kruskal algorithm, written fresh here.

Input contract from the brief and kit: /input holds graph.txt (or one
<id>.in file); line one is "n m", then m edge lines "u v w" with
vertices numbered 0..n-1. Output: one line in /output/answer.txt and
/output/<stem>.out with the total weight of a minimum spanning tree,
-1 if the graph is disconnected, 0 for a single vertex.

Speed notes: self-loops never help, so they are dropped while reading.
When n fits in 18 bits each edge becomes one packed integer
(weight shifted above both endpoints), letting a plain int sort do the
ordering; bigger graphs use (w, u, v) tuples instead. Union-find uses
path halving plus union by size, and the scan stops as soon as the
tree has its n-1 edges. INPUT_FILE / OUTPUT_FILE overrides exist for
local testing against the kit examples.
"""
import os


def find_files():
    env_in = os.environ.get("INPUT_FILE")
    env_out = os.environ.get("OUTPUT_FILE")
    if env_in and env_out:
        return env_in, [env_out]
    listing = sorted(os.listdir("/input"))
    chosen = "graph.txt" if "graph.txt" in listing else listing[0]
    stem = chosen[:-3] if chosen.endswith(".in") else chosen.rsplit(".", 1)[0]
    return "/input/" + chosen, ["/output/answer.txt", "/output/" + stem + ".out"]


def root_of(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def mst_weight(n, m, numbers):
    if n <= 1:
        return 0
    parent = list(range(n))
    comp_size = [1] * n
    edges = []
    push = edges.append
    triples = numbers[2:2 + 3 * m]
    packed = n < 262144
    for i in range(0, len(triples) - 2, 3):
        a, b, w = triples[i], triples[i + 1], triples[i + 2]
        if a == b:
            continue
        push((w << 36) | (a << 18) | b) if packed else push((w, a, b))
    edges.sort()
    total = 0
    joined = 0
    find = root_of
    for edge in edges:
        if packed:
            w, a, b = edge >> 36, (edge >> 18) & 262143, edge & 262143
        else:
            w, a, b = edge
        ra, rb = find(parent, a), find(parent, b)
        if ra == rb:
            continue
        if comp_size[ra] < comp_size[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        comp_size[ra] += comp_size[rb]
        total += w
        joined += 1
        if joined == n - 1:
            return total
    return -1


def run():
    source, targets = find_files()
    with open(source, "rb") as handle:
        numbers = list(map(int, handle.read().split()))
    answer = mst_weight(numbers[0], numbers[1], numbers) if len(numbers) >= 2 else -1
    for target in targets:
        folder = os.path.dirname(target)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w") as handle:
            handle.write("%d\n" % answer)


if __name__ == "__main__":
    run()

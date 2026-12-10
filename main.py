# Shortest Path Blitz: Fastest Solver Wins
# Per-source Dijkstra (binary heap, packed ints) with early stop, plus
# Dial's bucket algorithm when edge weights are tiny. Flat, allocation-
# light hot loop; exact integer distances (no floats anywhere).
import os
from heapq import heappush, heappop

INF = 1 << 62
SHIFT = 15
MASK = (1 << 15) - 1

# Grading mounts the case at /input and expects /output; the env overrides
# exist only so the solver can be timed locally on synthetic cases.
IN_DIR = os.environ.get("SPB_INPUT_DIR", "/input")
OUT_DIR = os.environ.get("SPB_OUTPUT_DIR", "/output")


def main():
    # --- locate the single input case -------------------------------------
    names = os.listdir(IN_DIR)
    in_name = None
    for nm in names:
        if nm.endswith(".in"):
            in_name = nm
            break
    if in_name is None:
        in_name = names[0]
    with open(IN_DIR + "/" + in_name, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    N = nums[0]
    M = nums[1]
    Q = nums[2]

    ans = [-1] * Q

    # --- fast path: no edges at all ---------------------------------------
    if M == 0:
        # only s == t can be reached (distance 0)
        idx = 3
        out = []
        for qi in range(Q):
            s = nums[idx]
            t = nums[idx + 1]
            idx += 2
            out.append("0" if s == t else "-1")
        _write_out(in_name, "\n".join(out))
        return

    # --- build adjacency (list of lists of (v, w)) + max edge weight ------
    adj = [[] for _ in range(N)]
    max_w = 0
    idx = 3
    for _ in range(M):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if w > max_w:
            max_w = w
        adj[u].append((v, w))

    # --- group queries by source; s == t answered at once -----------------
    qs_by_src = {}
    idx = 3 + 3 * M
    for qi in range(Q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[qi] = 0
        else:
            lst = qs_by_src.get(s)
            if lst is None:
                qs_by_src[s] = [(qi, t)]
            else:
                lst.append((qi, t))
    # free the raw numbers; the adjacency + queries are all we keep
    del nums

    if not qs_by_src:
        _write_out(in_name, "\n".join(str(a) for a in ans))
        return

    dist = [INF] * N
    touched = []
    is_target = bytearray(N)

    # Dial pays only when weights are tiny (bucket scan is O(max_dist)).
    use_dial = max_w <= 256 and max_w * N <= 200000

    for src, qlist in qs_by_src.items():
        # distinct targets for this source, each with its query indices
        targets = {}
        for qi, t in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)

        if not adj[src]:
            # source has no outgoing edge: every target is unreachable
            continue

        distinct = list(targets)
        for t in distinct:
            is_target[t] = 1
        remaining = len(distinct)
        dist[src] = 0
        touched.append(src)

        if use_dial:
            _dial(src, adj, dist, touched, is_target, remaining, targets,
                  ans, max_w)
        else:
            _dijkstra(src, adj, dist, touched, is_target, remaining,
                      targets, ans)

        # any target never settled is unreachable (ans stays -1)
        for t in distinct:
            is_target[t] = 0
        for u in touched:
            dist[u] = INF
        touched.clear()

    _write_out(in_name, "\n".join(map(str, ans)))


def _dijkstra(src, adj, dist, touched, is_target, remaining, targets, ans):
    push = heappush
    pop = heappop
    infl = INF
    sh = SHIFT
    mk = MASK
    heap = [src]  # packed (dist << 15) | node; dist 0 here
    while heap:
        x = pop(heap)
        d = x >> sh
        u = x & mk
        if d != dist[u]:
            continue
        if is_target[u]:
            is_target[u] = 0
            for qi in targets[u]:
                ans[qi] = d
            remaining -= 1
            if remaining == 0:
                break
        du = d
        for v, w in adj[u]:
            nd = du + w
            if nd < dist[v]:
                if dist[v] == infl:
                    touched.append(v)
                dist[v] = nd
                push(heap, (nd << sh) | v)


def _dial(src, adj, dist, touched, is_target, remaining, targets, ans,
          max_w):
    infl = INF
    nbuckets = max_w + 1
    buckets = [[] for _ in range(nbuckets)]
    buckets[0].append(src)
    inqueue = 1
    cur = 0
    while inqueue:
        while not buckets[cur % nbuckets]:
            cur += 1
        b = buckets[cur % nbuckets]
        while b:
            u = b.pop()
            inqueue -= 1
            d = dist[u]
            if d != cur:
                continue
            if is_target[u]:
                is_target[u] = 0
                for qi in targets[u]:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    return
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == infl:
                        touched.append(v)
                    dist[v] = nd
                    buckets[nd % nbuckets].append(v)
                    inqueue += 1


def _write_out(in_name, text):
    if in_name.endswith(".in"):
        out_name = in_name[:-3] + ".out"
    else:
        out_name = in_name + ".out"
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_DIR + "/" + out_name, "w") as f:
        f.write(text)
        if not text.endswith("\n"):
            f.write("\n")
    # Fast exit: skip interpreter shutdown (flushes already done above).
    os._exit(0)


main()

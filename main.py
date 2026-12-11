import gc
import os
import sys

gc.disable()


def solve(data):
    head = data.split(None, 2)
    if len(head) < 2:
        return 0
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    nums = list(map(int, data.split()))
    wi = nums[4::3]
    us = nums[2::3]
    vs = nums[3::3]
    need = n - 1
    idx = range(m) if m == need else sorted(range(m), key=wi.__getitem__)
    total = 0
    taken = 0
    if m > 8 * n:
        # Dense: component labels; scanning an edge is two lookups, and
        # relabelling costs O(n log n) total, tiny next to m scans.
        comp = list(range(n))
        members = [[i] for i in range(n)]
        for i in idx:
            cu = comp[us[i]]
            cv = comp[vs[i]]
            if cu != cv:
                if len(members[cu]) < len(members[cv]):
                    cu, cv = cv, cu
                for x in members[cv]:
                    comp[x] = cu
                members[cu] += members[cv]
                members[cv] = []
                total += wi[i]
                taken += 1
                if taken == need:
                    break
    else:
        # Union-find; parent[root] is the negated component size.
        parent = [-1] * n
        for i in idx:
            ru = us[i]
            while parent[ru] >= 0:
                p = parent[ru]
                if parent[p] >= 0:
                    parent[ru] = parent[p]
                ru = p
            rv = vs[i]
            while parent[rv] >= 0:
                p = parent[rv]
                if parent[p] >= 0:
                    parent[rv] = parent[p]
                rv = p
            if ru != rv:
                if parent[ru] > parent[rv]:
                    ru, rv = rv, ru
                parent[ru] += parent[rv]
                parent[rv] = ru
                total += wi[i]
                taken += 1
                if taken == need:
                    break
    return total if taken == need else -1


def main():
    idir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    odir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = None
    try:
        for f in os.listdir(idir):
            if f.endswith('.in'):
                name = f
                break
    except OSError:
        pass
    if name is not None:
        with open(os.path.join(idir, name), 'rb') as fh:
            data = fh.read()
        out = (str(solve(data)) + '\n').encode()
        path = os.path.join(odir, name[:-3] + '.out')
        try:
            with open(path, 'wb') as fh:
                fh.write(out)
        except FileNotFoundError:
            os.makedirs(odir, exist_ok=True)
            with open(path, 'wb') as fh:
                fh.write(out)
    else:
        data = sys.stdin.buffer.read()
        if data.split():
            sys.stdout.write(str(solve(data)) + '\n')


if __name__ == '__main__':
    main()

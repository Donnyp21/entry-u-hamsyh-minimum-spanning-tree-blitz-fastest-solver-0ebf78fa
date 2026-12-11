import gc
import os
import sys

gc.disable()


def mst_weight(raw):
    fields = raw.split(None, 2)
    if len(fields) < 2:
        return 0
    vertices = int(fields[0])
    edges = int(fields[1])
    if vertices == 1:
        return 0
    if edges < vertices - 1:
        return -1
    flat = list(map(int, raw.split()))
    weight = flat[4::3]
    tail = flat[2::3]
    head = flat[3::3]
    target = vertices - 1
    order = range(edges) if edges == target else sorted(range(edges), key=weight.__getitem__)
    total = 0
    picked = 0
    if edges > 8 * vertices:
        label = list(range(vertices))
        roster = [[v] for v in range(vertices)]
        for e in order:
            a = label[tail[e]]
            b = label[head[e]]
            if a != b:
                if len(roster[a]) < len(roster[b]):
                    a, b = b, a
                for v in roster[b]:
                    label[v] = a
                roster[a] += roster[b]
                roster[b] = []
                total += weight[e]
                picked += 1
                if picked == target:
                    break
    else:
        link = [-1] * vertices
        for e in order:
            ra = tail[e]
            while link[ra] >= 0:
                nxt = link[ra]
                if link[nxt] >= 0:
                    link[ra] = link[nxt]
                ra = nxt
            rb = head[e]
            while link[rb] >= 0:
                nxt = link[rb]
                if link[nxt] >= 0:
                    link[rb] = link[nxt]
                rb = nxt
            if ra != rb:
                if link[ra] > link[rb]:
                    ra, rb = rb, ra
                link[ra] += link[rb]
                link[rb] = ra
                total += weight[e]
                picked += 1
                if picked == target:
                    break
    return total if picked == target else -1


def run():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    case = None
    try:
        for fname in os.listdir(in_dir):
            if fname.endswith('.in'):
                case = fname
                break
    except OSError:
        pass
    if case is None:
        payload = sys.stdin.buffer.read()
        if payload.split():
            sys.stdout.write(str(mst_weight(payload)) + '\n')
        return
    with open(os.path.join(in_dir, case), 'rb') as fh:
        payload = fh.read()
    answer = (str(mst_weight(payload)) + '\n').encode()
    dest = os.path.join(out_dir, case[:-3] + '.out')
    try:
        with open(dest, 'wb') as fh:
            fh.write(answer)
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        with open(dest, 'wb') as fh:
            fh.write(answer)


if __name__ == '__main__':
    run()

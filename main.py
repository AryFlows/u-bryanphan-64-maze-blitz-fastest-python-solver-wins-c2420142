import os
import sys

_TBL = bytes(1 if i == 35 else 0 for i in range(256))
_TBL_BIT = bytes(48 if i == 35 else 49 for i in range(256))


def plain_bfs(g, W, s, e):
    st = g.translate(_TBL)
    st[s] = 1
    front = [s]
    d = 0
    while front:
        d += 1
        nf = []
        app = nf.append
        for u in front:
            v = u - 1
            if st[v] == 0:
                if v == e:
                    return d
                st[v] = 1
                app(v)
            v = u + 1
            if st[v] == 0:
                if v == e:
                    return d
                st[v] = 1
                app(v)
            v = u - W
            if st[v] == 0:
                if v == e:
                    return d
                st[v] = 1
                app(v)
            v = u + W
            if st[v] == 0:
                if v == e:
                    return d
                st[v] = 1
                app(v)
        front = nf
    return -1


def bit_bibfs(W, s, e, openm, nbits):
    fs = 1 << (nbits - 1 - s)
    fe = 1 << (nbits - 1 - e)
    vs = fs
    ve = fe
    vs_prev = 0
    ve_prev = 0
    rems = openm & ~vs
    reme = openm & ~ve
    ds = 0
    de = 0
    cs = 1
    ce = 1
    while fs and fe:
        if cs <= ce:
            nf = ((fs << 1) | (fs >> 1) | (fs << W) | (fs >> W)) & rems
            ds += 1
            if nf & ve:
                return ds + de - 1 if (nf & ve_prev) else ds + de
            vs_prev = vs
            vs |= nf
            rems ^= nf
            fs = nf
            cs = nf.bit_count()
        else:
            nf = ((fe << 1) | (fe >> 1) | (fe << W) | (fe >> W)) & reme
            de += 1
            if nf & vs:
                return ds + de - 1 if (nf & vs_prev) else ds + de
            ve_prev = ve
            ve |= nf
            reme ^= nf
            fe = nf
            ce = nf.bit_count()
    return -1


def solve_one(rows, R, C):
    W = C + 2
    N = W * (R + 2)
    g = bytearray(b'#' * N)
    pos = W + 1
    for row in rows:
        g[pos:pos + C] = row
        pos += W
    s = g.find(83)
    e = g.find(69)
    if e == s - 1 or e == s + 1 or e == s - W or e == s + W:
        return 1
    openm = int(g.translate(_TBL_BIT), 2)
    L = (openm >> 1) & openm
    Rr = (openm << 1) & openm
    U = (openm >> W) & openm
    D = (openm << W) & openm
    J = (L & Rr & (U | D)) | (U & D & (L | Rr))
    oc = openm.bit_count()
    if oc and J.bit_count() * 25 < oc * 2:
        return plain_bfs(g, W, s, e)
    return bit_bibfs(W, s, e, openm, N)


def run(data):
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    app = out.append
    for _ in range(t):
        R = int(toks[idx])
        C = int(toks[idx + 1])
        idx += 2
        rows = toks[idx:idx + R]
        idx += R
        app(str(solve_one(rows, R, C)))
    return '\n'.join(out)


def main():
    indir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = None
    try:
        for fn in os.listdir(indir):
            if fn.endswith('.in'):
                name = fn
                break
    except OSError:
        name = None
    if name is None:
        sys.stdout.write(run(sys.stdin.buffer.read()))
        return
    with open(os.path.join(indir, name), 'rb') as f:
        data = f.read()
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, name[:-3] + '.out'), 'w') as f:
        f.write(run(data))


if __name__ == '__main__':
    main()

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    with os.scandir(in_dir) as it:
        for entry in it:
            if entry.name.endswith(".in"):
                in_name = entry.name
                break
        else:
            raise SystemExit("no .in file found in input dir")

    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()

    toks = data.split()
    t = int(toks[0])
    idx = 1
    results = []
    append_res = results.append

    WALL = 35  # ord('#')
    OPEN = 46  # ord('.')

    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        w = c + 2
        grid = bytearray(b"#") * ((r + 2) * w)
        for i in range(1, r + 1):
            row = toks[idx]
            idx += 1
            base = i * w + 1
            grid[base:base + c] = row

        s = grid.find(b"S")
        e = grid.find(b"E")
        grid[s] = WALL  # start visited immediately
        grid[e] = OPEN

        dist = 0
        frontier = [s]
        found = False
        while frontier:
            dist += 1
            nxt = []
            append = nxt.append
            g = grid
            target = e
            for p in frontier:
                q = p + 1
                if g[q] == OPEN:
                    if q == target:
                        found = True
                        break
                    g[q] = WALL
                    append(q)
                q = p - 1
                if g[q] == OPEN:
                    if q == target:
                        found = True
                        break
                    g[q] = WALL
                    append(q)
                q = p + w
                if g[q] == OPEN:
                    if q == target:
                        found = True
                        break
                    g[q] = WALL
                    append(q)
                q = p - w
                if g[q] == OPEN:
                    if q == target:
                        found = True
                        break
                    g[q] = WALL
                    append(q)
            if found:
                break
            frontier = nxt

        append_res(dist if found else -1)

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, in_name[:-3] + ".out")
    with open(out_path, "wb") as fh:
        fh.write("\n".join(map(str, results)).encode("ascii") + b"\n")


main()

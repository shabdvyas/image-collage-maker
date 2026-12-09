#!/usr/bin/env python3
"""
image_collage_maker.py - Combine 2-4 PPM images into a grid collage.

Each input image is resized (nearest neighbour) to a cell, then placed
in a grid with an optional gap/border colour. Stdlib only, no PIL needed.

Usage:
    python3 image_collage_maker.py a.ppm b.ppm c.ppm d.ppm out.ppm [--cols 2]
    python3 image_collage_maker.py --demo
"""
import argparse
import sys


def read_ppm(path):
    with open(path, "rb") as f:
        if f.readline().strip() != b"P6":
            raise ValueError(f"Not a P6 PPM file: {path}")
        tokens = []
        while len(tokens) < 3:
            line = f.readline()
            if not line:
                raise ValueError("Truncated PPM header")
            tokens.extend(line.split(b"#")[0].split())
        width, height, maxval = int(tokens[0]), int(tokens[1]), int(tokens[2])
        data = f.read(width * height * 3)
    if len(data) < width * height * 3:
        raise ValueError("Truncated PPM pixel data")
    return width, height, maxval, [tuple(data[i:i + 3]) for i in range(0, len(data), 3)]


def write_ppm(path, width, height, maxval, pixels):
    with open(path, "wb") as f:
        f.write(f"P6\n{width} {height}\n{maxval}\n".encode())
        f.write(bytes(b for px in pixels for b in px))


def resize(pixels, width, height, new_w, new_h):
    out = []
    for y in range(new_h):
        sy = y * height // new_h
        for x in range(new_w):
            sx = x * width // new_w
            out.append(pixels[sy * width + sx])
    return out


def make_collage(images, cols, cell_w, cell_h, gap, bg=(255, 255, 255)):
    rows = (len(images) + cols - 1) // cols
    out_w = cols * cell_w + (cols + 1) * gap
    out_h = rows * cell_h + (rows + 1) * gap
    canvas = [bg] * (out_w * out_h)
    for idx, (w, h, _m, px) in enumerate(images):
        cell = resize(px, w, h, cell_w, cell_h)
        r, c = divmod(idx, cols)
        ox, oy = gap + c * (cell_w + gap), gap + r * (cell_h + gap)
        for y in range(cell_h):
            for x in range(cell_w):
                canvas[(oy + y) * out_w + ox + x] = cell[y * cell_w + x]
    return out_w, out_h, canvas


def make_demo_image(path, base, width=80, height=60):
    pixels = []
    for y in range(height):
        for x in range(width):
            pixels.append(((base + x) % 256, (base * 2 + y) % 256,
                           (base + x + y) % 256))
    write_ppm(path, width, height, 255, pixels)


def main(argv=None):
    p = argparse.ArgumentParser(description="Combine PPM images into a grid collage.")
    p.add_argument("inputs", nargs="*", help="2-4 input PPM files")
    p.add_argument("output", nargs="?", help="Output PPM file")
    p.add_argument("--cols", type=int, default=2, help="Columns in the grid")
    p.add_argument("--cell", type=int, default=80, help="Cell width/height in px")
    p.add_argument("--gap", type=int, default=6, help="Gap between cells in px")
    p.add_argument("--demo", action="store_true")
    args = p.parse_args(argv)

    if args.demo or not args.inputs:
        inputs = []
        for i, base in enumerate([0, 60, 120, 180]):
            name = f"demo_{i + 1}.ppm"
            make_demo_image(name, base)
            inputs.append(name)
        dst = args.output or "demo_collage.ppm"
        print(f"Demo images created: {', '.join(inputs)}")
    else:
        inputs = args.inputs
        dst = args.output
        if not (2 <= len(inputs) <= 4):
            p.error("provide 2 to 4 input images")
        if not dst:
            p.error("output file is required")

    images = [read_ppm(path) for path in inputs]
    out_w, out_h, canvas = make_collage(images, args.cols, args.cell, args.cell,
                                        args.gap)
    write_ppm(dst, out_w, out_h, 255, canvas)
    print(f"Collage: {len(inputs)} images -> {dst} ({out_w}x{out_h}, "
          f"{args.cols} cols, {args.cell}px cells, {args.gap}px gap).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

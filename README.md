# Image Collage Maker

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Stdlib Only](https://img.shields.io/badge/Dependencies-None%20(stdlib%20only)-orange)

Combine 2-4 PPM images into a grid collage with resizable cells and gaps.

## Features

- 100% Python standard library — no PIL, no external dependencies
- Works with real image files (PPM/PNG/BMP as applicable)
- Simple command-line interface with `--help`
- Built-in `--demo` mode that generates a sample image, so you can try it with no files

## How to Run

```bash
python3 image_collage_maker.py --demo
```

Or on your own image:

```bash
python3 image_collage_maker.py a.ppm b.ppm c.ppm d.ppm collage.ppm --cols 2
```

See all options with:

```bash
python3 image_collage_maker.py --help
```

## Example Output

```
Collage: 4 images -> collage.ppm (172x132, 2 cols, 80px cells, 6px gap).
```

## Author

**Shabd Vyas** — Junior AI Engineer | [github.com/shabdvyas](https://github.com/shabdvyas)

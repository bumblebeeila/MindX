import dis
import sys
from timeit import timeit

def a(x, y):
    return x + y

def b(x, y):
    result = x + y
    return result

dis.dis(a)
dis.dis(b)

rgb_tuple = (128, 64, 255)
rgb_list = [128, 64, 255]

print(sys.getsizeof(rgb_tuple))
print(sys.getsizeof(rgb_list))

N = 1_000_000

type RGB = tuple[int, int, int]

def darkenMax(
    r: int, g: int, b: int,
    v: int = 5
) -> RGB:
    return (
        max(r - v, 0),
        max(g - v, 0),
        max(b - v, 0)
    )

def darkenCustom(
    r: int, g: int, b: int,
    v: int = 5
) -> RGB:
    return (
        r - v if r > v else 0, 
        g - v if g > v else 0, 
        b - v if b > v else 0
    )

def lightenMin(
    r: int, g: int, b: int,
    v: int = 5
) -> RGB:
    return (
        min(r + v, 255), 
        min(g + v, 255), 
        min(b + v, 255)
    )

def lightenCustomV1(
    r: int, g: int, b: int,
    v: int = 5
) -> RGB:
    return (
        r + v if r + v <= 255 else 255, 
        g + v if g + v <= 255 else 255, 
        b + v if b + v <= 255 else 255
    )

def lightenCustomV2(
    r: int, g: int, b: int,
    v: int = 5
) -> RGB:
    r, g, b = r + v, g + v, b + v
    return (
        r if r <= 255 else 255, 
        g if g <= 255 else 255, 
        b if b <= 255 else 255
    )

def lightenCustomV3(
    r: int, g: int, b: int,
    v: int = 5
) -> RGB:
    r += v
    g += v
    b += v
    return (
        r if r <= 255 else 255, 
        g if g <= 255 else 255, 
        b if b <= 255 else 255
    )

def lightenCustomV4(
    r: int, g: int, b: int,
    v: int = 5
) -> RGB:
    limit = 255 - v
    return (
        r + v if r < limit else 255,
        g + v if g < limit else 255,
        b + v if b < limit else 255,
    )

# Build once whenever v changes:
v=5
LIGHTEN_LUT = tuple(min(i + v, 255) for i in range(256))

def lighten_lutV1(r: int, g: int, b: int, lut=LIGHTEN_LUT) -> RGB:
    return (lut[r], lut[g], lut[b])

def lighten_lutV2(rgb: RGB, lut=LIGHTEN_LUT) -> RGB:
    return (lut[rgb[0]], lut[rgb[1]], lut[rgb[2]])

tests = {
    "Tuple reconstruction": (
        "rgb = (128, rgb[1], rgb[2])",
        "rgb = (0, 0, 0)"
    ),
    "List modification": (
        "rgb[0] = 128",
        "rgb = [0, 0, 0]"
    ),
    "Separate variable": (
        "r = 128",
        "r, g, b = 0, 0, 0"
    ),
    "Tuple reference assignment": (
        "default_color = rgb",
        "rgb = (128, 64, 255)"
    ),

    "Darken max implementaion": (
        "darkenMax(*rgb)",
        "rgb = (128, 64, 255)"
    ),

    "Darken custom implementaion": (
        "darkenCustom(*rgb)",
        "rgb = (128, 64, 255)"
    ),

    "Lighten min implementaion": (
        "lightenMin(*rgb)",
        "rgb = (128, 64, 255)"
    ),

    "Lighten custom implementaion V1": (
        "lightenCustomV1(*rgb)",
        "rgb = (128, 64, 255)"
    ),

    "Lighten custom implementaion V2": (
        "lightenCustomV2(*rgb)",
        "rgb = (128, 64, 255)"
    ),

    "Lighten custom implemenation V3": (
        "lightenCustomV3(*rgb)",
        "rgb = (0, 0, 0)"
    ),

    "Lighten custom implemenation V4": (
        "lightenCustomV4(*rgb)",
        "rgb = (0, 0, 0)"
    ),

    "Lighten precomputed V1": (
        "lighten_lutV1(*rgb)",
        "rgb = (0, 0, 0)"
    ),

    "Lighten precomputed V2": (
        "lighten_lutV2(rgb)",
        "rgb = (0, 0, 0)"
    )
}

for name, (stmt, setup) in tests.items():
    elapsed = timeit(stmt, setup=setup, globals=globals(), number=N)

    print(f"{name:<30} {elapsed * 1e9 / N:>8.2f} ns/op")
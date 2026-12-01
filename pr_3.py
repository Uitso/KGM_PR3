from PIL import Image, ImageDraw

WIDTH, HEIGHT = 960, 540


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def convex_hull(points):
    pts = sorted(set(points))
    if len(pts) < 3:
        return pts
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


with open("DS6.txt") as f:
    points = [tuple(map(int, line.split())) for line in f if line.strip()]

hull = convex_hull(points)

with open("hull.txt", "w") as f:
    f.writelines(f"{x} {y}\n" for x, y in hull)

image = Image.new("RGB", (WIDTH, HEIGHT), "white")
draw = ImageDraw.Draw(image)

for x, y in points:
    draw.point((x, HEIGHT - 1 - y), fill="black")

draw.line([(x, HEIGHT - 1 - y) for x, y in hull + hull[:1]], fill="blue", width=2)

image.save("result.png")
image.show()

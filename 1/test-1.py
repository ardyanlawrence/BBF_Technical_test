size = 41
center = size // 2
outer_radius = 18.5
inner_radius = 16.0

for y in range(size):
    row = ""
    for x in range(size):
        dist = ((x - center) ** 2 + (y - center) ** 2) ** 0.5
        if inner_radius < dist <= outer_radius:
            row += "."
        else:
            row += "#"
    print(row)

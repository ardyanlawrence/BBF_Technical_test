size = 41
center = size // 2
outer_r = 18.5
inner_r = 16.0

for y in range(size):
    row = ""
    for x in range(size):
        dist = ((x - center) ** 2 + (y - center) ** 2) ** 0.5
        if inner_r < dist <= outer_r:
            row += "."
        else:
            row += "#"
    print(row)

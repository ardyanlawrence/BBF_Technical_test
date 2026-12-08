size = 40
center = size // 2
outer_r = 18.0
inner_r = 16.0

for y in range(size):
    row = ""
    for x in range(size):
        dist = ((x - center) ** 2 + (y - center) ** 2) ** 0.5
        # row += "."
        if inner_r < dist <= outer_r:
            row += "."
        else:
            row += "#"
    print(row)

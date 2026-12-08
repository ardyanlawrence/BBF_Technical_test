class CirclePattern:
    def __init__(self, size=41, inner_radius=16.0, outer_radius=18.5):
        self.size = size
        self.center = size // 2
        self.inner_radius = inner_radius
        self.outer_radius = outer_radius

    def generate(self):
        for y in range(self.size):
            row = ""

            for x in range(self.size):
                dist = ((x - self.center) ** 2 +
                        (y - self.center) ** 2) ** 0.5

                if self.inner_radius < dist <= self.outer_radius:
                    row += "."
                else:
                    row += "#"

            print(row)


pattern = CirclePattern(size=41, inner_radius=16.0, outer_radius=18.5)
pattern.generate()

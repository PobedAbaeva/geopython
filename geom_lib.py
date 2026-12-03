EPS = 1e-9

import math


def safe_acos(x):
    return math.acos(max(-1.0, min(1.0, x)))


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def get_central_symmetry(self, point):
        return Point(point.x * 2 - self.x, point.y * 2 - self.y)

    def get_projection(self, line):
        perpendicular = line.perpendicular(self)
        return intersection(line, perpendicular)

    def distance_to_line(self, line):
        return abs(line.a * self.x + line.b * self.y - line.c) / math.hypot(line.a, line.b)

    def get_axial_symmetry(self, line):
        projection = self.get_projection(line)
        return self.get_central_symmetry(projection)

    def __eq__(self, point):
        if not isinstance(point, Point):
            return NotImplemented
        return math.isclose(self.x, point.x, abs_tol=EPS) and math.isclose(self.y, point.y, abs_tol=EPS)

    def __ne__(self, point):
        return not self == point

    def __repr__(self):
        return f"Point({self.x}, {self.y})"


def is_colinear(point1: Point, point2: Point, point3: Point):
    return math.isclose((point2.x - point1.x) * (point3.y - point1.y), 
                        (point3.x - point1.x) * (point2.y - point1.y), 
                        abs_tol=EPS)


def distance(point1: Point, point2: Point):
    return math.sqrt((point1.x - point2.x) ** 2 + (point1.y - point2.y) ** 2)


def square_distance(point1: Point, point2: Point):
    return (point1.x - point2.x) ** 2 + (point1.y - point2.y) ** 2


class Line:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def is_in_line(self, point: Point):
        return math.isclose(self.a * point.x + self.b * point.y, self.c)

    def __repr__(self):
        return f"Line {self.a}x + {self.b}y = {self.c}"

    def perpendicular(self, point: Point):
        return Line(self.b, -self.a, self.b * point.x - self.a * point.y)
    
    def projection_of_point(self, point):
        return intersection(self, self.perpendicular(point))

    def distance_to_point(self, point):
        return abs(self.a * point.x + self.b * point.y - self.c) / math.hypot(self.a, self.b)

    def angle_to(self, other):
        n1, n2 = math.hypot(self.a, self.b), math.hypot(other.a, other.b)
        cos_a = (self.a * other.a + self.b * other.b) / (n1 * n2)
        cos_a = max(-1.0, min(1.0, cos_a))
        return safe_acos(abs(cos_a))

    def parallel(self, point):
        return Line(self.a, self.b, self.a * point.x + self.b * point.y)

    def get_central_symmetry(self, point: Point):
        return Line(self.a, self.b, 2 * self.a * point.x + 2 * self.b * point.y - self.c)

    def get_axial_symmetry(self, axis):
        if abs(self.b) > EPS:
            point1 = Point(0, self.c / self.b)
            point2 = Point(1, (self.c - self.a) / self.b)
        else:
            point1 = Point(self.c / self.a, 0)
            point2 = Point(self.c / self.a, 1)
        new_point1 = point1.get_axial_symmetry(axis)
        new_point2 = point2.get_axial_symmetry(axis)

        return get_line(new_point1, new_point2)

    def __eq__(self, other):
        if (math.isclose(self.a, 0, abs_tol=EPS) and math.isclose(self.b, 0, abs_tol=EPS)) or \
           (math.isclose(other.a, 0, abs_tol=EPS) and math.isclose(other.b, 0, abs_tol=EPS)):
            return math.isclose(self.a, other.a, abs_tol=EPS) and math.isclose(self.b, other.b, abs_tol=EPS) and math.isclose(self.c, other.c, abs_tol=EPS)
        return (math.isclose(self.a * other.b, self.b * other.a, abs_tol=EPS) and
                math.isclose(self.a * other.c, self.c * other.a, abs_tol=EPS) and
                math.isclose(self.b * other.c, self.c * other.b, abs_tol=EPS))

    def __ne__(self, other):
        return not self == other


def get_line(point1: Point, point2: Point) -> Line:
    a = point1.y - point2.y
    b = point2.x - point1.x
    c = a * point1.x + b * point1.y
    return Line(a, b, c)


def is_parallel(line1: Line, line2: Line):
    return math.isclose(line1.a * line2.b, line1.b * line2.a, abs_tol=EPS)


def intersection(line1: Line, line2: Line):
    if is_parallel(line1, line2):
        return None
    d = line1.a * line2.b - line1.b * line2.a
    x = (line1.c * line2.b - line2.c * line1.b) / d
    y = (line1.a * line2.c - line2.a * line1.c) / d
    return Point(x, y)


class Segment:
    def __init__(self, point1: Point, point2: Point):
        self.point1 = point1
        self.point2 = point2
        self.square_dist = square_distance(point1, point2)
        self.line = get_line(self.point1, self.point2)

    def get_length(self):
        return math.sqrt(self.square_dist)

    def get_square_length(self):
        return self.square_dist

    def get_points(self):
        return (self.point1, self.point2)

    def get_mid(self):
        return Point((self.point1.x + self.point2.x) / 2, (self.point1.y + self.point2.y) / 2)

    def is_in_segment(self, point):
        if not self.line.is_in_line(point):
            return False
        if not (min(self.point1.x, self.point2.x) - EPS <= point.x <= max(self.point1.x, self.point2.x) + EPS):
            return False
        if not (min(self.point1.y, self.point2.y) - EPS <= point.y <= max(self.point1.y, self.point2.y) + EPS):
            return False
        return True

    def get_per_bisector(self):
        return self.line.perpendicular(self.get_mid())

    def projection_of(self, point):
        return self.line.projection_of_point(point)

    def get_central_symmetry(self, point):
        return Segment(self.point1.get_central_symmetry(point), self.point2.get_central_symmetry(point))

    def get_axial_symmetry(self, line):
        return Segment(self.point1.get_axial_symmetry(line), self.point2.get_axial_symmetry(line))

    def __eq__(self, other):
        return math.isclose(self.get_square_length(), other.get_square_length(), rel_tol=EPS)

    def __ne__(self, other):
        return self.get_square_length() != other.get_square_length()

    def __repr__(self):
        return f"Segment({self.point1}, {self.point2})"


def divide_segment(segment: Segment, ratio: float) -> Point:
    point1 = segment.get_points()[0]
    point2 = segment.get_points()[1]
    x = point1.x + (point2.x - point1.x) * ratio
    y = point1.y + (point2.y - point1.y) * ratio
    return Point(x, y)


class Circle:
    def __init__(self, center: Point, radius):
        self.center = center
        self.radius = radius

    def get_radius(self):
        return self.radius

    def get_diameter(self):
        return 2 * self.radius

    def get_center(self):
        return self.center

    def get_area(self):
        return math.pi * self.radius * self.radius

    def get_length(self):
        return 2 * math.pi * self.radius

    def intersection_with_line(self, line):
        foot = line.projection_of_point(self.center)
        d = distance(foot, self.center)
        if d > self.radius + EPS:
            return []
        n = math.hypot(line.a, line.b)
        dx, dy = line.b / n, -line.a / n
        if math.isclose(d, self.radius, abs_tol=EPS):
            return [foot]
        h = math.sqrt(self.radius ** 2 - d ** 2)
        return [Point(foot.x + h * dx, foot.y + h * dy), Point(foot.x - h * dx, foot.y - h * dy)]

    def intersection_with_circle(self, other):
        d = distance(self.center, other.center)
        if d > self.radius + other.radius + EPS:
            return []
        if d < abs(self.radius - other.radius) - EPS:
            return []
        if math.isclose(d, 0, abs_tol=EPS):
            if math.isclose(self.radius, other.radius, abs_tol=EPS):
                raise ValueError("The circles coincide")
            return []
        a = (self.radius ** 2 - other.radius ** 2 + d ** 2) / (2 * d)
        h_sq = max(0.0, self.radius ** 2 - a ** 2)
        h = math.sqrt(h_sq)
        x0 = self.center.x + a * (other.center.x - self.center.x) / d
        y0 = self.center.y + a * (other.center.y - self.center.y) / d
        if math.isclose(h, 0, abs_tol=EPS):
            return [Point(x0, y0)]
        dx = h * (other.center.y - self.center.y) / d
        dy = h * (other.center.x - self.center.x) / d
        return [Point(x0 + dx, y0 - dy), Point(x0 - dx, y0 + dy)]

    def get_central_symmetry(self, point):
        return Circle(self.center.get_central_symmetry(point), self.radius)

    def get_axial_symmetry(self, line):
        return Circle(self.center.get_axial_symmetry(line), self.radius)

    def __eq__(self, other):
        return self.radius == other.radius

    def __ne__(self, other):
        return self.radius != other.radius

    def __repr__(self):
        return f"Circle(center={self.center}, radius={self.radius})"


class Polygon:
    def __init__(self, *points):
        self.points = list(points)
        self.num_points = len(self.points)
        for i in range(self.num_points):
            if is_colinear(self.points[i], self.points[(i + 1) % self.num_points], self.points[(i + 2) % self.num_points]):
                raise ValueError("три вершины не должны быть на одной прямой")
        self.segs = [Segment(self.points[x], self.points[(x + 1) % self.num_points]) for x in range(self.num_points)]
        self.lengths = [self.segs[x].get_length() for x in range(self.num_points)]
        self.perimeter = sum(self.lengths)

    def get_perimeter(self):
        return self.perimeter

    def get_semiperimeter(self):
        return self.perimeter / 2

    def get_points(self):
        return self.points

    def get_sides(self):
        return self.segs

    def get_lengths(self):
        return self.lengths

    def get_area(self):
        s = 0.0
        n = self.num_points
        for i in range(n):
            x1, y1 = self.points[i].x, self.points[i].y
            x2, y2 = self.points[(i + 1) % n].x, self.points[(i + 1) % n].y
            s += x1 * y2 - x2 * y1
        return abs(s) / 2

    def get_centroid(self):
        n = self.num_points
        area2 = 0.0
        cx = cy = 0.0
        for i in range(n):
            x1, y1 = self.points[i].x, self.points[i].y
            x2, y2 = self.points[(i + 1) % n].x, self.points[(i + 1) % n].y
            cross = x1 * y2 - x2 * y1
            area2 += cross
            cx += (x1 + x2) * cross
            cy += (y1 + y2) * cross
        if math.isclose(area2, 0, abs_tol=EPS):
            return Point(sum(p.x for p in self.points) / n,
                        sum(p.y for p in self.points) / n)
        return Point(cx / (3 * area2), cy / (3 * area2))

    def get_central_symmetry(self, point):
        new_points = [p.get_central_symmetry(point) for p in self.points]
        return Polygon(*new_points)

    def get_axial_symmetry(self, line):
        new_points = [p.get_axial_symmetry(line) for p in self.points]
        return Polygon(*new_points)

    def __repr__(self):
        return f"Polygon({self.points})"


class Triangle(Polygon):
    def __init__(self, *points):
        if len(points) == 1 and isinstance(points[0], (list, tuple)):
            points = points[0]
        super().__init__(*points)
        self.point1 = self.points[0]
        self.point2 = self.points[1]
        self.point3 = self.points[2]
        self.seg1 = self.segs[0]
        self.seg2 = self.segs[1]
        self.seg3 = self.segs[2]
        self.line1 = get_line(self.point1, self.point2)
        self.line2 = get_line(self.point2, self.point3)
        self.line3 = get_line(self.point1, self.point3)
        self.a = self.lengths[0]
        self.b = self.lengths[1]
        self.c = self.lengths[2]
        self.p = (self.a + self.b + self.c) / 2
        self.area = math.sqrt(self.p * (self.p - self.a) * (self.p - self.b) * (self.p - self.c))

    def angles_type(self):
        squares = [self.a ** 2, self.b ** 2, self.c ** 2]
        total = sum(squares)
        twice_max = 2 * max(squares)
        if math.isclose(total, twice_max):
            return "прямоугольный"
        if total < twice_max:
            return "тупоугольный"
        return "остроугольный"

    def seg_type(self):
        if self.a == self.b and self.a == self.c:
            return "равносторонний"
        elif self.a == self.b or self.a == self.c or self.b == self.c:
            return "равнобедренный"
        return "разносторонний"

    def get_area(self):
        return self.area

    def get_medians(self):
        return [
            Segment(self.point1, self.seg2.get_mid()), 
            Segment(self.point2, self.seg3.get_mid()), 
            Segment(self.point3, self.seg1.get_mid())
        ]

    def get_heights(self):
        foot1 = self.line2.projection_of_point(self.point1)
        foot2 = self.line3.projection_of_point(self.point2)
        foot3 = self.line1.projection_of_point(self.point3)
        return [
            Segment(self.point1, foot1),
            Segment(self.point2, foot2),
            Segment(self.point3, foot3)
        ]

    def get_angles(self):
        a, b, c = self.a, self.b, self.c
        ang1 = safe_acos((a * a + c * c - b * b) / (2 * a * c))
        ang2 = safe_acos((a * a + b * b - c * c) / (2 * a * b))
        ang3 = safe_acos((b * b + c * c - a * a) / (2 * b * c))
        return [ang1, ang2, ang3]

    def get_inscribed_radius(self):
        return self.area / self.p

    def get_circumscribed_radius(self):
        return self.a * self.b * self.c / (self.area * 4)

    def get_list_excircled_radius(self):
        return [self.area / (self.p - self.a), self.area / (self.p - self.b), self.area / (self.p - self.c)]

    def get_excircled_radius(self, vertex: Point):
        if vertex != self.point1 and vertex != self.point2 and vertex != self.point3:
            raise ValueError("point doesn't triangle's vertex")
        if vertex == self.point1:
            return self.area / (self.p - self.b)
        if vertex == self.point2:
            return self.area / (self.p - self.c)
        return self.area / (self.p - self.a)

    def get_orthocenter(self):
        height1 = self.line1.perpendicular(self.point3)
        height2 = self.line2.perpendicular(self.point1)
        return intersection(height1, height2)

    def get_centroid(self):
        median1 = get_line(self.point1, self.seg2.get_mid())
        median2 = get_line(self.point2, self.seg3.get_mid())
        return intersection(median1, median2)

    def get_middles(self):
        return [self.seg1.get_mid(), self.seg2.get_mid(), self.seg3.get_mid()]

    def get_inscribed_centre(self):
        bisector1 = get_line(self.point1, self._bisector_foot(self.point1, self.point2, self.point3))
        bisector2 = get_line(self.point2, self._bisector_foot(self.point2, self.point1, self.point3))
        return intersection(bisector1, bisector2)

    def get_inscribed_circle(self):
        return Circle(self.get_inscribed_centre(), self.get_inscribed_radius())

    def get_euler_circle(self):
        med_triangle = Triangle(*self.get_middles())
        return med_triangle.get_circumscribed_circle()

    def get_euler_line(self):
        c = self.get_centroid()
        o = self.get_orthocenter()
        if c == o:
            return None
        return get_line(c, o)

    def get_circumscribed_centre(self):
        return intersection(self.seg1.get_per_bisector(), self.seg2.get_per_bisector())

    def get_circumscribed_circle(self):
        return Circle(self.get_circumscribed_centre(), self.get_circumscribed_radius())

    def get_bisectors(self):
        return [
            Segment(self.point1, self._bisector_foot(self.point1, self.point2, self.point3)),
            Segment(self.point2, self._bisector_foot(self.point2, self.point1, self.point3)),
            Segment(self.point3, self._bisector_foot(self.point3, self.point1, self.point2)),
        ]

    def _bisector_foot(self, vertex, p1, p2):
        r = distance(vertex, p1) / distance(vertex, p2)
        return Point((p1.x + r * p2.x) / (1 + r), (p1.y + r * p2.y) / (1 + r))

    def __eq__(self, other):
        return sorted([self.a, self.b, self.c]) == sorted([other.a, other.b, other.c])

    def __ne__(self, other):
        return not self == other

    def __xor__(self, other):
        return set([sorted(self.get_lengths())[i] / sorted(other.get_lengths())[i] for i in range(3)])

    def __repr__(self):
        return f"Triangle({self.points})"


def create_triangle_by_sides(a: float, b: float, c: float) -> Triangle:
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError(f"Треугольника со сторонами {a}, {b}, {c} не существует")

    A = Point(0.0, 0.0)
    B = Point(c, 0.0)
    c_x = (b ** 2 + c ** 2 - a ** 2) / (2.0 * c)
    square_c_y = b ** 2 - c_x ** 2
    if square_c_y < 0:
        square_c_y = 0.0
    c_y = math.sqrt(square_c_y)
    C = Point(c_x, c_y)
    return Triangle([A, B, C])


def main():
    pass


if __name__ == "__main__":
    main()
from geom_lib import *
import math

triangle = create_triangle_by_sides(a=14, b=15, c=13)

# Получаем стороны треугольника
seg_AB, seg_BC, seg_CA = triangle.get_sides()

# 1) Находим точку M (середина AC)
M = seg_CA.get_mid() 

# 2) Находим точку K на стороне BC (BK = 9, KC = 5).
# Вся сторона BC = 14, значит отношение BK / BC = 9 / 14
K = divide_segment(seg_BC, 9.0 / 14.0)

# Расстояние от M до K
length_MK = distance(M, K)
print(f"1. Расстояние от M до K: {round(length_MK, 4)}")

# Площадь четырехугольника ABKM
# Создаем многоугольник из точек A, B, K, M
quad = Polygon(triangle.point1, triangle.point2, K, M)
print(f"2. Площадь четырехугольника ABKM: {round(quad.get_area(), 4)}")

# 3) Высота из A до BC
# Метод get_heights() возвращает список высот [из A, из B, из C]
# Высота из A — это первая в списке
height_A = triangle.get_heights()[0].get_length()
print(f"3. Высота из A до BC: {round(height_A, 4)}")

# 4) Радиус описанной окружности треугольника MKC
# Создаем новый треугольник из точек M, K, C
triangle_MKC = Triangle([M, K, triangle.point3])
R_MKC = triangle_MKC.get_circumscribed_radius()
print(f"4. Радиус описанной окружности треугольника MKC: {round(R_MKC, 4)}")
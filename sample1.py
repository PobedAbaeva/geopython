from geom_lib import *


# Создаем треугольник ABC
A = Point(0, 0)
B = Point(4, 0)
C = Point(0, 3)
triangle = Triangle([A, B, C])

# Можем узнать некоторые величины:
print(f"Длины сторон треугольника: {triangle.get_lengths()}")
print(f"Углы треугольника (в радианах): {triangle.get_angles()}")
print(f"Площадь треугольника: {triangle.get_area()}")
print(f"Периметр треугольника: {triangle.get_perimeter()}")
print(f"Радиус вписанной окружности: {triangle.get_inscribed_radius()}")
print(f"Радиус описанной окружности: {triangle.get_circumscribed_radius()}")
print(f"Радиусы вневписанных окружностей: {triangle.get_list_excircled_radius()}")
print()

# Найдём тип треугольника по углам и сторонам
print(f"Тип треугольника по углам: {triangle.angles_type()}")
print(f"Тип треугольника по сторонам: {triangle.seg_type()}")
print()

# Можем найти различные точки в треугольнике
print(f"Ортоцентр: {triangle.get_orthocenter()}")
print(f"Точка пересечения медиан (центроид): {triangle.get_centroid()}")
print(f"Точка пересечения биссектрис (инцентр): {triangle.get_inscribed_centre()}")
print(f"Центр описанной окружности: {triangle.get_circumscribed_centre()}")
print(f"Середины сторон: {triangle.get_middles()}")
print()

# Также можем найти различные отрезки в треугольнике
print(f"Стороны треугольника: {triangle.get_sides()}")
print(f"Биссектрисы треугольника: {triangle.get_bisectors()}")
print(f"Медианы треугольника: {triangle.get_medians()}")
print(f"Высоты треугольника: {triangle.get_heights()}")
print()

# Тоже самое с окружностями:
print(f"Вписанная окружность: {triangle.get_inscribed_circle()}")
print(f"Описанная окружность: {triangle.get_circumscribed_circle()}")
print()

# Интересные объекты в треугольнике:
print(f"Прямая Эйлера: {triangle.get_euler_line()}")
print(f"Окружность Эйлера: {triangle.get_euler_circle()}")
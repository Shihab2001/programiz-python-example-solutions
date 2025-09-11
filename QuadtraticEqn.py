
import cmath

a=int(input('Enter the vale of a: '))
b=int(input('Enter the vale of b: '))
c=int(input('Enter the vale of c: '))
d=(b**2) - (4*a*c)

solution1=(-b - cmath.sqrt(d)) / (2*a)
solution2=(-b + cmath.sqrt(d)) / (2*a)

print(f'The solutions are {solution1},{solution2}')
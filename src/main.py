import datetime
from utils import add, subtract, multiply, divide

print("Name: Partha Sarathi Paul")
print("Date:", datetime.date.today())

print("Addition:", add(10, 5))
print("Subtraction:", subtract(10, 5))
print("Multiplication:", multiply(10, 5))
print("Division:", divide(10, 5))
print("Division by zero:", divide(10, 0))
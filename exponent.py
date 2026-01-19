import sys

if len(sys.argv) == 3:
    base = int(sys.argv[1])
    exp = int(sys.argv[2])
else:
    base = 2
    exp = 5

print("Power of positive Exponents:", base ** exp)
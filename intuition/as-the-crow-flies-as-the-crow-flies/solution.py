import math

def distance(a, b):
    # a = [x1, y1], b = [x2, y2]
    total = 0
    for i in range(len(a)):
        total += (b[i] - a[i])**2
    return math.sqrt(total)

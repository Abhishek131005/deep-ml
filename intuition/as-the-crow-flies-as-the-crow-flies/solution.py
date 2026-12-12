def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    dist = 0
    for i in range(len(a)):
        dist += (b[i] - a[i])**2
    return dist**0.5

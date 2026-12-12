def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    prod = 1
    for num in factors:
        prod *= num
    return prod**(1/len(factors))
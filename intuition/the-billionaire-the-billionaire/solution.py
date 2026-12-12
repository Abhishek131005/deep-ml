def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    n = len(salaries)
    salaries.sort()
    if n%2 == 0:
        return (salaries[n//2 - 1] + salaries[n//2])/2
    else:
        return salaries[n//2]


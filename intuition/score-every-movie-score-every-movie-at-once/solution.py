def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    ROWS = len(movies)
    COLS = len(movies[0])
    result = []

    for r in range(ROWS):
        total = 0
        for c in range(COLS):
            total += movies[r][c] * taste[c]
        result.append(total)
    return result
from configs.config import TOP_N

def recommend(movie, matrix, similarity):
    if movie not in matrix.columns:
        return ["Movie not found"]
    
    idx = list(matrix.columns).index(movie)
    distances = similarity[idx]
    
    movies = sorted(
        list(enumerate(distances)),
        key = lambda x: x[1],
        reverse = True
    )[1: TOP_N+1]
    
    return [matrix.columns[i[0]] for i in movies]
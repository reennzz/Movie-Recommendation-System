import pickle
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity
from configs.config import MODEL_PATH
from src.preprocessing import preprocess

def build():
    df = preprocess()
    
    #user movie matrix
    matrix = df.pivot_table(
        index = 'userId',
        columns = 'title',
        values = 'rating'
    ).fillna(0)
    
    #similarity
    similarity = cosine_similarity(matrix.T)
    
    #save model
    Path(MODEL_PATH).mkdir(parents=True, exist_ok=True)
    pickle.dump(matrix, open(MODEL_PATH + "matrix.pkl", "wb"))
    pickle.dump(similarity, open(MODEL_PATH + "similarity.pkl", "wb"))
    
    print("Model built and save!")

if __name__ == "__main__":
    build()

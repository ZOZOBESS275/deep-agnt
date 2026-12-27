import numpy as np


def top_k_search(query, documents, k):
    """Return the k most similar documents as [(index, score), ...], best first."""
    
    distance_document = cosine_similarity(query,documents)

    top_k_list = []

    if k <= 0:
        return top_k_list

    else:
        if k>=len(distance_document):
            k=len(distance_document)
            descending_distance_index = np.argsort(-distance_document)
        else:
            descending_distance_index = np.argpartition(-distance_document,k)
        
        for i in range(k):

            top_k_list.append(
                (int(descending_distance_index[i]),distance_document[descending_distance_index[i]])
            )    
    
        return top_k_list

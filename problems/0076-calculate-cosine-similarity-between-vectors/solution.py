import numpy as np

def cosine_similarity(v1: np.ndarray, v2: np.ndarray) -> float:
    """
    Calculate the cosine_similarity of two vectors.
    Args:
        vec1 (numpy.ndarray): 1D array representing the first vector.
        vec2 (numpy.ndarray): 1D array representing the second vector.
    Returns:
        The cosine_similarity of the two vectors.
    """
    # Implement your code here
    pass
    #ensure inputs are numpy arrays
    v1=np.asarray(v1)
    v2=np.asarray(v2)

    #constraint 1: Input vectors cannot be empty
    if v1.size==0 or v2.size==0:
        raise ValueError("Input vectors cannot be empty.")

    #constraint 2: both input vectors must have the same shape
    if v1.shape != v2.shape:
        raise ValueError(
            f"Input vectors must have the same shape. got {v1.shape} and" f"{v2.shape}."
    )    

    #calculate magnitudes(l2 norm)
    norm_v1 =np.linalg.norm(v1)
    norm_v2 =np.linalg.norm(v2)

    #constraint 3:Input vectors cannot have zero magnitude
    if norm_v1 == 0 or norm_v2 == 0:
        raise ValueError("Input vectors cannot have zero magnitude")

    #calculate dot product and divide the product of magnitude
    dot_product = np.dot(v1,v2)
    similarity = dot_product/(norm_v1 * norm_v2)
    return float(similarity)
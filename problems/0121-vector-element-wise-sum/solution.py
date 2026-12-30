def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    pass
    #check if the vectors have incompatible dimensions.
    if len(a) != len(b):
        return -1
    #compute the element wise sum
    return [x+y for x,y in zip(a,b)]


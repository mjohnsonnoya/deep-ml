def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    # Return the element-wise sum of vectors 'a' and 'b'.
    # If vectors have different lengths, return -1.
    if len(b) != len(a):
        return -1
    c = []
    for i in range(len(b)):
        c.append(a[i] + b[i])
    
    return c
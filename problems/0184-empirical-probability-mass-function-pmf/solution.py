from collections import Counter
def empirical_pmf(samples):
    """
    Given an iterable of integer samples, return a list of (value, probability)
    pairs sorted by value ascending.
    """
    # TODO: Implement the function
    counts = Counter(samples)

    pmf = []

    for key, value in counts.items():
        pmf.append((key, value/len(samples)))
    
    return pmf


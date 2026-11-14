import numpy as np
import math
from collections import defaultdict

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: List or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    counter = defaultdict(int)

    maxFreq = 1
    maxVal = data[0]

    for val in data:
        counter[val] += 1
        if counter[val] > maxFreq:
            maxVal = val
            maxFreq = counter[val]
    


    n = len(data)

    mean = 1/n * sum(data)

    median = 1/2 * (data[math.floor(0.5 * (n - 1))] + data[ math.ceil(0.5 * (n - 1))])

    variance = 1/n * sum((val - mean)**2 for val in data)

    standard_deviation = np.sqrt(variance)

    percentile25 = 1/2 * (data[math.floor(0.25 * (n - 1))] + data[math.ceil(0.25 * (n - 1))])

    percentile75 = 1/2 * (data[math.floor(0.75 * (n - 1))] + data[math.ceil(0.75 * (n - 1))])

    interquartile_range = percentile75 - percentile25

    return {
        'mean': mean,
        'median': median,
        'mode': maxVal,
        'variance': variance,
        'standard_deviation': standard_deviation,
        '25th_percentile': percentile25,
        '50th_percentile': median,
        '75th_percentile': percentile75,
        'interquartile_range': interquartile_range
    }
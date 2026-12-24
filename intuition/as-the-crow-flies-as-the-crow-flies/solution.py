import numpy as np

def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    array_a = np.array(a)
    array_b = np.array(b)

    diff_a_b = array_a - array_b
    
    return np.linalg.norm(diff_a_b, ord=2)
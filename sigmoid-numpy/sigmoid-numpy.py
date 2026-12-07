import numpy as np

def sigmoid(x):
    """
    Vectorized sigmoid function.
    """
    y = 1/(1+(1/np.exp(x)))
    return y
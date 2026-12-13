import numpy as np


def feed_ranker_layer_norm(x: np.ndarray, eps: float) -> np.ndarray:
    """
    x: length-d feature vector.
    eps: small positive constant.

    mu = mean(x)
    v = population variance of x (divide by d, not d - 1)
    xhat_i = (x_i - mu) / sqrt(v + eps)

    No learnable scale or bias. Return xhat.
    """
    # TODO: population variance, eps added inside the sqrt.
    mean = np.mean(x)
    var = np.sum(np.square(x-mean))/len(x)
    stdev = np.sqrt(var+eps)
    xhat = (x-mean)/stdev
    return xhat    
    pass

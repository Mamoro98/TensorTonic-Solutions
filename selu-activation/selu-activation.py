import math

def selu(x: list) -> list:
    """
    Returns SELU values. Rounding to four decimal places is optional.
    """
    # Write code here
    x = np.asarray(x, dtype=float)
    return np.where(x>0, 1.0507*x, 1.0507*1.6733* (np.exp(x) - 1) )
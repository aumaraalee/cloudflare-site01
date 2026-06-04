def add(a, b):
    """
    返回两个数的和。

    仅接受 int 或 float，若类型不符合则抛出 TypeError。
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Both arguments must be int or float.")
    return a + b

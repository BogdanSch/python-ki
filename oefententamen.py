def group_by_first(data: list[tuple[str, list[object]]]) -> dict[str, list[object]]:
    """
    >>> group_by_first([])
    {}
    >>> group_by_first([('x', [3, 5]), ('y', [10]), ('x': [1])])
    {'x': }
    """
    result = dict()
    
    for item in data:
        collection = result.setdefault(item[0], [])
        for value in item[1]:
            collection.append(value)
            
    return result 
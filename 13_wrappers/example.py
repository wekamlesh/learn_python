def multiplier(factor):
    return lambda value: value * factor


print(multiplier(3)(4))

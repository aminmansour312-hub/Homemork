def flatten(lst):
    if not lst:
        return []
    if isinstance(lst[0], list):
        return flatten(lst[0])
    else:
        return [lst[0]] + flatten(lst[1:])
    

print(flatten([[5,8,9],[],[7,9,[],6,4]]))
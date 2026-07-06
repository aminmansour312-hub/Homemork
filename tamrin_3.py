def deep_max_depth(data):
    
    if type(data[0]) == int or type(data[0]) == float:

        if len(data) != 1:

            return max(data[0],deep_max_depth(data[1:]))
        
        else:

            return data[0]
    
    else:

        if len(data) != 1:

            return max(deep_max_depth(data[0]),deep_max_depth(data[1:]))
        
        else:

            return deep_max_depth(data[0])





def deep_sum(data):

    if type(data[0]) == int or type(data[0]) == float:

        if len(data) != 1:

            return data[0] + deep_sum(data[1:])
        else:
            return data[0]
        
    
    elif type(data[0]) == list: 
        
        if len(data) != 1:

            return deep_sum(data[0]) + deep_sum(data[1:])
        else:

            return deep_sum(data[0])
    




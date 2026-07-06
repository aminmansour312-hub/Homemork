def in_list_of_lists(l, e):

    if e in l[0] or len(l) == 1:
        return e in l[0]
    
    else:
        return in_list_of_lists( l[1:] , e )
    

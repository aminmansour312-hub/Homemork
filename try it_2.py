def pairwise_div(Lnum, Ldenom):

    assert 0 not in Ldenom , "The second list must not contain zero."
    
    if len(Lnum) == len(Ldenom):
        l = []
        for i in range(len(Lnum)):

            
            a = Lnum[i] / Ldenom[i]
            l.append(a)

        
        print(l)
    else:
         print("The lengths of the two lists are not equal")



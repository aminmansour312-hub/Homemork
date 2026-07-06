
def pairwise_div(Lnum, Ldenom):

    
    if len(Lnum) == len(Ldenom):
        l = []
        for i in range(len(Lnum)):

            try:
                a = Lnum[i] / Ldenom[i]
                l.append(a)
            except:
                raise ZeroDivisionError("The second list must not contain zero.")
        
        print(l)
    else:
         print("The lengths of the two lists are not equal")





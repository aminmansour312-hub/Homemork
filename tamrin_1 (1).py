def compress_string_recur(s):
    
    if len(s) == 1 or s.count(s[0]) == len(s):
        return f"{s[0]}{s.count(s[0])}"
    
    else:
        return f"{s[0]}{s.count(s[0])}" + compress_string_recur(s[s.count(s[0]):])




print(compress_string_recur("ffffggggaa"))



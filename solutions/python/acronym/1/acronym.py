def abbreviate(words):
    writing = False
    abbr = words[0]
    for i in words:
        if i ==' ' or i =='-':
            writing = True
            continue
        elif writing == True and i in "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ":
            abbr+=i.upper()
            writing=False
    return abbr
            
            
    
    

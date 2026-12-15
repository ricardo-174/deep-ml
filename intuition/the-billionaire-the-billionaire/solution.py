def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    ordered = sorted(salaries)
    if len(ordered)%2 == 1:
        return ordered[len(ordered)//2]
    else:
        return (ordered[len(ordered)//2]+ordered[len(ordered)//2-1])/2
    
    
    pass

def shortest(a):
    item1 = "biggestThingInTheUniverse"
    for item in a:
        if len(item) < len(item1): 
            item1 = item
    return item1
    
        
    


if __name__ == "__main__":
    my_list = ["adele", "mark", "dorothy", "tim", "hedy", "richard"]

    result = shortest(my_list)
    print(result)
def histogram(a):

    dict ={}
    for item in a:
        if item in a and item not in dict:
            dict[item] = ["*"]
        else:
            dict[item].append("*")
    #return dict
   
    
    for key, value in dict.items():
        print(f"{key} {''.join(value)}")
 




if __name__ == "__main__":
    histogram("statistically")
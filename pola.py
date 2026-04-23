for i in range (1,6):
    for j in range (1,6):
        if i == 3 or j == 3:
            print("*", end=" ")
        else :
            print("-", end=" ")
    print() 
    
print ("="*20)
for i in range (1,6):
    for j in range (1,6):
        if i == 1 or j == 1 or i == 5 or j == 5 :
            print ("+", end=" ")
        else :
            print ("-", end=" ")
    print()
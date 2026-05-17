#Arithmetic and Geometric Progression Calculator
if __name__ == '__main__':
    a=[]
    a1=int(input("Enter the first term of progression\n")) #First term of progression
    n=int(input("Enter the number of terms\n")) #Number of terms
    user_select=input("Enter 'q' or 'd' to choose your type of progression:\n")

    current_term=a1

    #Entering Common difference and Common ratio
    if user_select == "q":
        q = int(input("Enter the common ratio of progression:\n"))
    elif user_select == "d":
        d = int(input("Enter the common difference of progression:\n"))

    #Creating our progression sequence
    for i in range(n):
        if user_select=="q":
            if a1==0:
               print("Your a1 is equal to 0")#Because we cant get geometric progression with a1=0
            a.append(current_term)
            current_term=current_term*q
        elif user_select=="d":
            a.append(current_term)
            current_term=current_term+d
    print("We have our progression",a)

    #Progression operations
    while True:
        op_type=input("\nWhat kind of operation do you want to do?\n "
                      "1. To calculate the sum of progression\n "
                      "2. To calculate the term of progression\n"
                      "3. Exit\n")
        #In case if user chose geometric progression
        if user_select=="q":
            if op_type=="1":
                S=((q**n-1)*a[0])/(q-1)
                print("Your Sum is",S)
            elif user_select=="2":
                z=int(input("Enter the number of the term of progression you want to calculate:\n"))
                az=q**(z-1)*a[0]
                print("Here is the term of progression you wanted",az)
        #In case if user chose arithmetic progression
        if user_select=="d":
            if op_type=="1":
                S=((2*a[0]+d*(n-1))/2)*n
                print("Your Sum is",S)
            elif op_type=="2":
                z=int(input("Enter the number of the term of progression you want to calculate:\n"))
                az=a[0]+d*(z-1)
                print("Here is the term of progression you wanted",az)
        if op_type=="3":
            print("Goodbye")
            break
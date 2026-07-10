# ==================================================================================================================================
'''................................... Determination of odd and even number ....................................    '''
'''  In this program we will take a postive integer input from user and check whether the number is odd or even .'''

# ==================================================================================================================================

# Taking input from the user 

Number = int(input("Enter any positive integer : "))

# Now by the help of ifelse we are applying conditions..

if Number % 2 == 0 :
    print("The number is even : ")
else :
    print("The number is odd :")


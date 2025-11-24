import random
'''
1 for Snake 
-1 for water 
0 for gun 
'''
computer=random.choice([-1,0,1])
youstr=input("Enter Your choice: ")
youDict={"s":1 ,"w":-1, "g":0}
reverseDict={1:"Snake", -1:"Water",0:"Gun"}
you=youDict[youstr]
#by now we have 2 numbers (variables),you and computer
print(f"You chose{reverseDict[you]}\n Computer Chose {reverseDict[computer]}")
if(computer==you):
    print("Its a draw")
else:
    if(computer==-1 and you==1):   
        print("You win")
    elif(computer==-1 and you==0):   
        print("You lose")
    elif(computer==1 and you==-1):
        print("You lose")
    elif(computer==1 and you==0):
        print("You Win")
    elif(computer==0 and you==-1):
        print("You Win")
    elif(computer==0 and you==1):
        print("You lose")
    else:
        print("Something went wrong!")
#  computer -and -you 
# another way to run the same program 

# if((computer -you)==-1 or (computer-you)==2):
#     print("You lose")
# else:
#     print("You Win")
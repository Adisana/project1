#this code completed at tgh print stage very easily using mathematical logic but this is not that much readable as before 
import random
'''
1 for snake
-1 for water
0 for gun
'''
computer=random.choice([1,-1,0])
youstr=input("Enter your choice: ")
youDict={"s":1,"w":-1,"g":0}
reverseDict={1:"snake", -1:"water", 0:"gun"}

you=youDict[youstr]

print(f"you chose {reverseDict[you]} \n computer chose {reverseDict[computer]}")

if (computer == you):
   print("Its a draw")
else:
    if (computer - you) ==-2 or (computer -you)  == 1:
        print ("you win ")
         
    else:
         print("you lose") 
             
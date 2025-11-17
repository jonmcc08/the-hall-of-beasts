#Start 

#Story
print("The game starts with you waking up on the floor infront of 3 doors.")
print("You have no idea what this place is or how you got there.")
print("But you do know that it is not smart to stay still for long.")

#Randomizing results
import random
contents = ["Monster,Chest,Trap"]


#First choice
while True:     
first_door_choice = input("What door ?")("""             
[A] Door 1
[B] Door 2
[C] Door 3 
<""")

first_door_choice_result = random.choice(contents)

if first_door_choice == "A":
    print(f"You open door 1 and find {first_door_choice_result}!")

elif first_door_choice == "B":
    print(f"You open door 2 and find {first_door_choice_result}!")

elif first_door_choice == "C":
    print(f"You open door 3 and find {first_door_choice_result}!")

else:
    print("EROR! Invalid input please try again.")





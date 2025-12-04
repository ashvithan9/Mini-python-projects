import random
print("Welcome to the official Rock Paper Scissor Game!")

r_p_c=["rock","paper","scissor"]

user = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors:"))
user_selection=r_p_c[user]


computer=random.randint(0,2)
computer_selection=r_p_c[computer]



r_p_c_images=['''   
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
,
'''
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
'''
,

''' 
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)

'''
              ]

user_selection_image=r_p_c_images[user]
computer_selection_image=r_p_c_images[computer]


print("You choose: "+user_selection)
print(user_selection_image)

print("Computer choose: "+computer_selection)
print(computer_selection_image)







if user_selection==computer_selection:
    print("It's a Draw!")

elif user_selection=="rock" and computer_selection=="paper":
    print("You Lose!")

elif user_selection=="rock" and computer_selection=="scissor":
    print("You Win!")

elif user_selection=="paper" and computer_selection=="rock":
    print("You Win!")

elif user_selection=="scissor" and computer_selection=="paper":
    print("You Lose!")

elif user_selection=="scissor" and computer_selection=="scissor":
    print("You Win!")

elif user_selection=="paper" and computer_selection=="scissor":
    print("You Lose!")






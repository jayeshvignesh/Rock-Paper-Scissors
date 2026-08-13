rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

#Write your code below this line 👇
import random
hc=int(input("What do you chose? Type 0 for Rock, 1 for Paper, or 2 for Scissors.\n"))
if hc==0:
  str(hc)
  hc=rock
  print(hc)
elif hc==1:
  str(hc)
  hc=paper
  print(hc)
else:
  str(hc)
  hc=scissors
  print(hc)

cc=random.randint(0,2)

if cc==0:
  str(cc)
  cc=rock
  print("Computer chose:")
  print(cc)
elif cc==1:
  str(cc)
  cc=paper
  print("Computer chose:")
  print(cc)
else:
  str(cc)
  cc=scissors
  print("Computer chose:")
  print(cc)

if hc==rock and cc==rock or hc==paper and cc==paper or hc==scissors and cc==scissors:
  print("It's a Tie!")
elif hc==rock and cc==paper or hc==paper and cc==scissors or hc==scissors and cc==rock:
  print("YOU LOSE")
elif hc==rock and cc==scissors or hc==paper and cc==rock or hc==scissors and cc==paper:
  print("YOU WIN!!!")
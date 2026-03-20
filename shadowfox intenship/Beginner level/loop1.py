import random
roll_6=0
roll_1=0
two_6_row=0
previous_roll=0
for i in range(20):
    roll=random.randint(1,6)
    print("Roll",i+1,":",roll)
    if roll==6:
        roll_6+=1
    if roll==1:
        roll_1+=1
    if roll==6 and previous_roll==6:
        two_6_row+=1
    previous_roll=roll
print("Number of times rolled 6: ",roll_6)
print("Number of times rolled 1 ",roll_1)
print("Number of times rolled two 6s in a row:",two_6_row)

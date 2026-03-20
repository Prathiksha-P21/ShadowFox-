total=100
done=0
for i in range(10):
    done+=10
    remaining=total-done
    if done==100:
        print("Congratulations You completed 100 jumping jacks")
        break
    tired=input("Are you tired?(yes/y or no/n):")
    if tired=="yes" or tired=="y":
        skip=input("Do you want to skip remaining sets?(yes/y or no/n):")
        if skip=="yes" or skip =="y":
            print("You completed a total of",done,"jumping jacks.")
        
    else:
        print("You have",remaining,"jumping jacks remaining.")

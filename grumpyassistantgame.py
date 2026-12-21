print("Do you want to meet the professor?")
print("I am his assistant, you have to pass my quiz in order to meet him")
print();

answer = input("What are action words called in english?\n")

if answer.lower() == "verbs":
    print("Correct, but we're just getting started")

else:
    print("Incorrect, your chances of meeting the Professor are low...")
print()

answer = input("Give me a 7 letter word with at least 3 vowels\n")
if len(answer) == 7:
    count_a = answer.count('a')
    count_e = answer.count('e')
    count_i = answer.count('i')
    count_o = answer.count('o')
    count_u = answer.count('u')

    count_vowels = count_a+count_e+count_i+count_o+count_u
    if counnt+vowels > 3:
        print("You gave so many vowels...")
    elif count_voewls < 3:
        print("That's less than three, pathetic.")
    else: 
        print("Exactly three vowels, good job...for now...")
else:
    print("Your english is so bad.")
    print("That didn't even have 8 letters")

print() 
sentence = input   
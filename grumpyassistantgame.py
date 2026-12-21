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
sentence = input("Give me a sentence ending with 'wise assistant' (no questions)\n")
if sentence.endswith('wise assistant'):
    print("You forgot the punctuation, pathetic.")

elif sentence.endswith('wise assistant.'):
    len_first = sentence.find(' ')
    if len_first < 5:
        print("The first word is too short.")

else:
    print("Oh no, you will make the professor really furious now.")
    
print()
print("Now pick your preffered appointment time for next week(A/B/C/D)")
print("A= 7 in the morning", "B= in the afternoon","C= 36 minutes past midnight", "D = 20 minutes after sunset")
appointment = input('Select your time slot (A/B/C/D)\n')

if appointment == 'A':
    print("bad timing, the professor will be asleep.")
if appointment == 'B':
    print("the professor might be doing work")
if appointment == 'C':
    print("the professor will be sleeping")
if appointment == 'D':
    print("The professor might be eating...")
    
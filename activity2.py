amount = int(input("please enter amount for withdrawn :"))

note_1 = amount//100
note_2 = (amount%100)//50
note_3 = ((amount%100)%50)//10
note_4 = (((amount%100)%50)%10)//1

print("notes of 100 ruppe" , note_1)
print("notes of 50 ruppe" , note_2)
print("notes of 10 ruppe" , note_3)
print("note of 1 rupee" , note_4)
Amount = int(input ("Enter the amount you want to withdraw :"))
note_1 = Amount//100
note_2 = (Amount%100)//50
note_3 = ((Amount%10)%50)//100

print("the note of 100 rupees are" , note_1)
print("the note of 50 rupees are" , note_2)
print("the note of 10 rupees are" , note_3)






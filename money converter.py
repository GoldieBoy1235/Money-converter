amount = int(input("Enter the Amount:"))

note_2000= amount//2000
note_500=(amount%2000)//500
note_50=((amount%2000)%500)//50
note_10=(((amount%2000)%500)%50)//10

print("The 2000 notes in Amount ("amount") is {note_2000}",amount,note_2000)
print("The 500 notes in Amount ("amount") is {note_500}",amount,note_500)
print("The 50 notes in Amount ("amount") is {note_50}",amount,note_50)
print("The 10 notes in Amount ("amount") is {note_10}",amount,note_10)

text = input("Enter the text:").lower()
words = text.split()
#print(words)

print("Total Words: ",len(words))
print("Total number of characters: ", len(text))

count =0
space_count =0

for ch in text:
    if ch != " ":
        count+=1
    
    if ch == " ":
        space_count+=1

print("Without space total character: ", count)
print("Total spaces: ", space_count)

vowels ="aeiou"
vowel_count = 0
consonant_count = 0

for ch in text:
    if ch in vowels:
        vowel_count+=1

    elif ch.isalpha():
        consonant_count+=1

print("Vowels:", vowel_count)
print("Consonants:", consonant_count)

digit_count = 0
for ch in text:
    if ch.isdigit():
        digit_count += 1

print("Digits:", digit_count)
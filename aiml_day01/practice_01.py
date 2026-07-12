#Find the largest number in a list.
numbers = [3, 7, 2, 9, 1]
largest = numbers[0]
for n in numbers:
    if n > largest:
        largest = n
print("The largest number is:", largest)

#Count the number of words in a sentence.
sentence = "The quick"
words = sentence.split(' ')
char_count = len(sentence)
word_count = len(words)
print("The number of words in the sentence are :", word_count)
# Print the first 5 characters of the sentence
print(sentence[::-1])
reverseString = ""
foundingVowel = []
while char_count > 0:    
    if(sentence[char_count-1] in ['a', 'e', 'i', 'o', 'u'] and sentence[char_count-1] not in foundingVowel):
        foundingVowel.append(sentence[char_count-1])
    print("The vowel is:", sentence[char_count-1])
    reverseString = sentence[char_count-1]+reverseString
    char_count -= 1    
print("The reversed sentence is:", reverseString)
print(foundingVowel)

def numericaltable(n):
    for i in range(1, 10):
        print(i*n)
numericaltable(23)

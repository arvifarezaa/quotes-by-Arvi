with open("quotes.txt", "a", encoding = "utf-8") as file:
    file.write("\nE. Ralph Waldo Emerson")
with open('quotes.txt', "r", encoding = "UTF-8") as file:
    data = file.read()
    print(data)
while True:
    answer = input("Want to add another quote? (yes/no)")
    answer = answer.lower()
    if answer == "yes":
        quote = input('Enter a quotes:')
        author = input("Enter an author:")
        file = open('quotes.txt', 'a', encoding = 'UTF-8')
        file.write("\n" + quote+"\n"+ "-" + author + "\n")
        file.close()
    else:
        break
with open('quotes.txt', "r", encoding = "UTF-8") as file:
    for line in file:
        print(line)
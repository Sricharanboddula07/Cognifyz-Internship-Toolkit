def count_words(filename):
    try:
        with open(filename, "r") as file:
            text = file.read().lower()  # read file and convert to lowercase
    except FileNotFoundError:
        print("File not found.")
        return

    # remove punctuation
    for ch in ",.!?;:'\"()-":
        text = text.replace(ch, " ")

    words = text.split()  
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) +1

    for word in sorted(word_count):
        print(word, ":", word_count[word])


# Example 
filename = input("Enter the filename: ")
count_words(filename)

def count_words_in_file(file_path):
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            words = content.split()
            return len(words)
    except FileNotFoundError:
        print("The file was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# Change the file path below to point to your desired file
source_file = "aisha.txt"

word_count = count_words_in_file(source_file)
if word_count is not None:
    print(f"The file '{source_file}' contains {word_count} words.")


'''

with open('sample.txt', 'w') as file:
    file.write("\nThis line is added in 'a' mode.")
print("Content appended to output.txt")
'''
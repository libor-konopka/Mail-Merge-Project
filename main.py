# PATH CONSTANTS
PLACEHOLDER = "[name]"
NAMES_PATH = "./Input/Names/invited_names.txt"
LETTER_PATH = "./Input/Letters/starting_letter.txt"

# 1. EXTRACT
# Names
with open(NAMES_PATH) as names_file:
    names = names_file.readlines() # Přečte soubor po řádcích a udělá z nich List

# Template Letter
with open(LETTER_PATH) as letter_file:
    letter_content = letter_file.read() # Přečte celý soubor jako jeden String

# 2. TRANSFORM
# Remove newline characters from names
names = [name.strip() for name in names]

# 3. LOAD
# Create personalized letters
for name in names:
    personalized_letter = letter_content.replace(PLACEHOLDER, name)
    with open(f"./Output/ReadyToSend/letter_for_{name}.txt", "w") as completed_letter:
        completed_letter.write(personalized_letter) 

import re
from collections import Counter


def count_specific_word(text, search_word):
    return text.lower().count(search_word.lower())



def identify_most_common_word(text):
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    if not words:
        return None

    word_count = Counter(words)
    return word_count.most_common(1)[0][0]



def calculate_average_word_length(text):
    words = re.findall(r'\b[a-zA-Z]+\b', text)

    if len(words) == 0:
        return 0.0

    total_length = 0

    for word in words:
        total_length += len(word)

    average = total_length / len(words)
    return float(average)



def count_paragraphs(text):
    if not text.strip():
        return 0

    paragraphs = re.split(r'\n\s*\n', text.strip())
    return len(paragraphs)



def count_sentences(text):
    if not text.strip():
        return 0


    text = re.sub(r'\bInc\.', 'Inc', text)
    text = re.sub(r'\bDr\.', 'Dr', text)

    sentences = re.split(r'(?<=[.!?])\s+', text.strip())

    return len([s for s in sentences if s.strip()])




try:
  
    with open("News Article for Python Assessment.txt", "r", encoding="utf-8") as file:
        article = file.read()

    print("\n===== NEWS ARTICLE ANALYSIS =====")


    search_word = input("\nEnter a word to search for: ")

    print("\n===== ANALYSIS RESULTS =====")

    print("Specific word count:",
          count_specific_word(article, search_word))

    print("Most common word:",
          identify_most_common_word(article))

    print("Average word length:",
          calculate_average_word_length(article))

    print("Number of paragraphs:",
          count_paragraphs(article))

    print("Number of sentences:",
          count_sentences(article))


    print("\n===== FIRST FIVE WORDS =====")

    words = re.findall(r'\b[a-zA-Z]+\b', article)

    for word in words[:5]:
        print(word)

   
    choice = "yes"

    while choice.lower() == "yes":

        search_word = input("\nEnter another word to search: ")

        if search_word:
            print("Word occurrences:",
                  count_specific_word(article, search_word))
        else:
            print("Please enter a valid word.")

        choice = input("Search for another word? (yes/no): ")

    print("\n===== ANALYSIS COMPLETE =====")

except FileNotFoundError:
    print("Error: News article file not found. Please check the file name.")


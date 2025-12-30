def count_words(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()
            words = text.split()
            return len(words)

    except FileNotFoundError:
        print("❌ Error: File not found.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


def main():
    filename = input("Enter the filename: ")
    word_count = count_words(filename)

    if word_count is not None:
        print(f"✅ Total number of words: {word_count}")


if __name__ == "__main__":
    main()

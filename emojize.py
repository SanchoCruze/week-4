import emoji

def main():
    text = input("Input: ")
    emojized = emoji.emojize(text, language="alias")
    
    print("Output:", emojized)

if __name__ == "__main__":
    main()

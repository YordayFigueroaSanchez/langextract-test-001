from langextract import LangExtract

def main():
    le = LangExtract()
    print(le.classify("Hello, how are you?"))
    
if __name__ == "__main__":
    main()

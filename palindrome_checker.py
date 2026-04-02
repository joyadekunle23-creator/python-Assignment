def palindrome():
    while True:
        print("WELCOME TO PALINDROME WORD CHECKER")
        word=input("Emter a palindrome word: ")
        wod= word[::-1]
        if word == wod:
            print("This is a palindrome word👋👏") 
        else:
            print("This is a palindrome word😒")
            return
        print("Thanks for the Patronage😍")
palindrome()


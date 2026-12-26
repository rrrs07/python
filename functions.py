# def hello():
#     print("Hello")

# name = input("What's your name? ")
# hello()
# print(name)


# def hello(to):
#     print("Hello,", to)

# name = input("What's your name? ")
# hello(name)


# def hello(to="world"):
#     print("Hello,", to)

# hello()
# name = input("What's your name? ")
# hello(name)


#defining a function later by main() function and calling it in the main() function
# def main():
#     name = input("What's your name? ")
#     hello()

# def hello(to="world"):
#     print("Hello,", to)

# main()


# def get_guess():
#     guess = int(input("your no: "))
#     return guess


# def main():
#     guess = get_guess()
#     if guess == 50:
#         print("correct")
#     else:
#         print("incorrect")
    
    

# main()


#side effect
emoticon = "v.v"

def main():
    global emoticon
    say("Hello everyone")
    emoticon = ".d"
    say("welconme")
    


def say(phrase):
    print(phrase + " " + emoticon)
    
main()
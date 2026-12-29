# i = 0
# while i < 5:
#     print("meow")
#     i += 1
    
    
    
# for _ in range(10):
#     print("hello world")

'''                                                          ''' 
    
# def main():
#     number = get_number()
#     meow(number)
    
# def get_number():
#     while True:
#         n = int(input("Enter value of n? "))
#         if n>0:
#             break
#     return n
    
# def meow(n):
#     for _ in range(n):
#         print("meow")   
    
# main()



'''          Lists         '''
"""  append, sort, sort(reverse=True), reverse, (idx, el)"""

# students = ["Henry", "Mat", "Anglo"]

# for student in students:
#     print(student)


'''                lists                          '''

# students = ["Henry", "Mat", "Anglo"]

# for i in range(len(students)):
#     print(i+1, students[i])


'''                  Dictionary                        '''

# students = {
#     "Harry": "Pottar",
#     "Iron": "Man",
#     "Spider": "Man"
# }

# print(students["Harry"])


# for student in students:
#     print(student, students[student])



'''                   list of dictionary                '''

# students = [
#     {"name": "Poar", "house": "Monar", "patronus": "Money"},
#     {"name": "Pottar", "house": "Man", "patronus": "Man"},
#     {"name": "Poar", "house": "Monar", "patronus": "Money"},
#     {"name": "Pottar", "house": "Man", "patronus": "Man"}
# ]

# for student in students:
#     print(student["name"], student["house"], sep="=")



'''                       mario                          '''
# def main():
#     square(3)
    
# def square(size):
    
#     #for each row
#     for i in range(size):
        
#         #for each brick in row
#         for j in range(size):
            
#             #print brick
#             print("*", end="")
            
#         print()
        
    
# main()

#another way to solve this

# def main():
#     square(3)
    
# def square(size):
#     for i in range(size):
#         print("*" * size)

# main()

# def main():
#     square1(3)
    
# def square1(size):
#     for i in range(size):
#         print_row(size)
        
# def print_row(width):
#     print("#" * width)

# main()


text = input("Greeting: ")

if text == "Hello":
    print("$0")
elif text == "Hello, Newman":
    print("$0")
elif text == "How you doing?":
    print("$20")
elif text == "What's happening?":
    print("$100")
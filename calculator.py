def main():
    x = int(input("what is x? "))
    print("x squared is", square(x))
    
def square(n):
    #return n*n
    #return n**3
    return pow(n, 2)
    
main()
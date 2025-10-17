#write a function to check if number is even or odd
a=int(input("enter the number"))
if a%2==0:
    print("a is an even number")
else:
    print("a is an odd number")




#write a function to reverse a string text= "apple"
def reverse_string(s):
    return(s)[::-1]
word ="apple"
print(reverse_string(word))







exp=lambda x,y,z:x+y+z
print(exp(5,5,5))

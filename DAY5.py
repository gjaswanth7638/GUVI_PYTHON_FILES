lst=[1,2,3,4,5]
target=4
if target in lst:
    print("the value is present")
else:
    print("the value is not present")



def is_palindrome(s):
    s=s.lower()
    if s==s[::-1]:
        return True
    else:
        return False
str1="malayalam"
if is_palindrome(str1):
    print(f"'{str1}'is a palindrome")
else:
    print(f"'{str1}'is not a palindrome")



num=int(input("enter the number:"))
factorial=1
for i in range(1,num+1):
    factorial*=i
print(f"the factorial of {num} is {factorial}")    



numbers=[1,2,3,4,5]
sum_of_squares=0
for num in numbers:
    if num%2==0:
        sum_of_squares+=num**2
        print("sum of squares of even numbers",sum_of_squares)


word="banana"
count=0
for ch in word:
    if ch=='a':
        count+=1
print("number of occurence of 'a'",count)        

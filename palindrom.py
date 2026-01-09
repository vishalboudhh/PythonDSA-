number = int(input("Enter the number: "))
num = number
result = 0

while num > 0:
    last_digit = num%10
    result = (result*10)+last_digit
    num = num//10

if number == result:
    print('Yes it is a palindrom')
else:
    print('No it is not a palindrom') 
def even_odd(n):
    if n % 2 == 0:
        return True
    else:
        return False

num = int(input("Enter a number: "))

result = even_odd(num)

if result:
    print("Number is Even")
else:
    print("Number is Odd")
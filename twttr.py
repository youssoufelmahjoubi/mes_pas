vowels = input("Input: ").lower()
output=""
for v in vowels:

    if v in ("a","e","i","o","u"):
        pass
    else :
        output +=v  
print("Output: ", output, end="")
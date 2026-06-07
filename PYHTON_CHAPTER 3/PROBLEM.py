a = input("Enter a name:")

print(f"Good Afternoon {a}")


name = input("Enter a name:")
date = input("Enter a date:")

print(f"Dear,\n{name}\nYou are Selected\n{date}")


letter = ''' Dear <|Name|>,
             You are Selected!
             <|Date|> '''

print(letter.replace("<|Name|>" , "Vaibhav").replace("<|Date|>" , "04 june 2026"))


a = "Vaibhav Nigam is a  brilliant  guy"

print(a.find("  "))

print(a.replace("  " , " "))

print(a)# String is immutable you can not change them by running function on them


letter = "Dear Bob,\nYou completed 3rd Chapter of python.\n\tCongrats!"

print(letter)

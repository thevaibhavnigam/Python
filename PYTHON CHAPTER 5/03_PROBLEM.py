s = set()
s.add(18)
s.add("18")

print(s)


s = set()
s.add(20)
s.add(20.0)
s.add("20")

print(s,len(s))


s = {}
print(type(s))


d = {}
name = input("Enter friends name: ")
lang = input("Enter language name: ")
d.update({name:lang})

name = input("Enter friends name: ")
lang = input("Enter language name: ")
d.update({name:lang})

name = input("Enter friends name: ")
lang = input("Enter language name: ")
d.update({name:lang}) 

name = input("Enter friends name: ")
lang = input("Enter language name: ")
d.update({name:lang})

print(d)

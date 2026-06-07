my_tuple = (1,2,3,2,4,5,2)
count_2 = my_tuple.count(2) #count
print(count_2)

my_tuple = (1,2,3,2,4,5,2)
index_3 = my_tuple.index(3) #insert
print(index_3)

tuple1 = (1,2,3)
tuple2 = (4,5,6)
concatenated = tuple1 + tuple2 #concatenation (+)
print(concatenated)

my_tuple = (1,2,3)
repeated = my_tuple *3  #repetition (*)
print(repeated)

my_tuple = (1,2,3)
print(2 in my_tuple) #membership (in)
print(4 in my_tuple)

my_tuple = (1,2,3,4)
print(len(my_tuple)) #length

my_tuple = (1,2,3,4,5,6)
print(min(my_tuple))
print(max(my_tuple))

my_tuple = (1,2,3,4,5)
sliced = my_tuple[1:4] #slicing
print(sliced)

my_tuple = (1, 2, 3)
a, b, c = my_tuple
print(a,b,c)
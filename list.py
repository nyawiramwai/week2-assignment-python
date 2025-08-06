my_list=[]
my_list.append("10")
my_list.append("20")
my_list.append("30")
my_list.append("40")
print("print my_list:",my_list)
my_list.insert(1,15)
print("after insert 15 at index 1:",my_list)
my_list.extend([50,60,70])
print("after extend:",my_list)
my_list.remove(70)
print("after remove:",my_list)
my_list = [int(x) for x in my_list]
my_list.sort()
print("after sort:", my_list)
index_of_30 = my_list.index(30)
print("indexof 30:",index_of_30)


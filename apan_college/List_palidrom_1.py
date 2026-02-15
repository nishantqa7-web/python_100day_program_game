list1= [1,2,1]
list2=[1,2,3]

# check the list 1 is palindrome or not

copy_list1 = list1.copy()
copy_list1.reverse()

if(copy_list1 == list1):
    print("list is palindrome")
else:
    print("list is not palindrome")
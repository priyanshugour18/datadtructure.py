## List 
#syntax of list

# list = [19,20,3,84,86,77,99]

# print(list)

##suprepower  of list  

#1  a list can store anykind of data type at the same time
#eg

# l = [12,2.4,"hello",[1,2,3,],True,(1,2,3,),print()]
# print(l)

#2 ordered
# list = [19,20,3,84,86,77,99]

# print(list[0])
# print(list[0:3])

## item assigning you can change any value in the list
#list = [19,20,3,84,86,77,99]

# list[3] = 30
# print(list)

## list can store multiple duplicate items

#list = [19,20,20,20,19,20,99]


##traversing of list

#a = [10,293,485,576,57585,4]

#method 1 -> traversing over elements

# for i in a:
#     print(i)

#method 2-> iterating over index 
# for i in range(5):
#    # print(a[i])
#    print(f"{i} -> {a[i]}")


    ## some basic commands in list
# a = [10,20,40,85,23,34]

# a.sort()
# print(a)

# a.reverse()
# print(a)

# a.append(8)
# print(a)

# a.insert(3,8)
# print(a)

# a.remove(85)
# print(a)

# print(len(a))

#a.copy
# a.extend(range(10,1001,100))


## to find largest number in list 
# a = [10,39,47,23,12,23]
# largest = -1

# for i in a:
#     if i > largest:
#         largest = i
# print(f"largest number is {largest}")

## to find smallest element in list
# a = [10,20,89,9,8,76,13,6]

# smallest = a[0]

# for i in a:
#     if i < smallest:
#         smallest = i
# print(f"smallest element is {smallest}")


##  calculate sum of all elements without using sum()
# a = [10,39,47,23,12,23]
#          # print(sum(a)) 
# sum = 0
# for i in a:
#     sum += i
# print(f"your sum is {sum}")


 ## print all elements in a list using for loop
# l = [12,2.4,"hello",[1,2,3,],True,(1,2,3,),print()]
# for i in l:
#     print(i)


## reverse a list with out reverse()
# a = [10,39,47,23,12,23]
#               #a.reverse()
# print(a[::-1])
      
        #using loop
# a = [10,39,47,23,12,23]
# for i in range(len(a)-1,-1,-1):
#     print(a[i], end=" ")

#     or 
# for i in a[::-1]:
#     print(i, end=" ")


## find second largest number in list
# a = [10,39,47,23,12,23]
# largest = -1
# second = -1

# for i in a:
#     if i > largest:
#         second = largest
#         largest = i
# print("second lagest value is", second)


## count even and odd number in list
# a = [10,39,47,23,12,23]
# even = 0
# odd = 0
# for i in a:
#     if i % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print("even counts are",even)
# print("odd counts are", odd)

## remove duplicate elements in a list
# a = [10,39,47,10,23,12,23]
# b = []

# for i in a:
#     if i not in b:
#         b.append(i)

# print(b)


## separarate positive and negative numbers int 2 list
# a = [10,-39,47,-10,23,-12,23]
# b = []
# c = []
# for i in a:
#     if i < 0:
#         b.append(i)
#     else:
#         c.append(i)
# print("negative list is",b)
# print("positive list is",c)
        

## find the common elements in the list
# a = [10,39,47,10,23,12,23]
# b = [10,27,35,35,60,12,35]

# for i in a:
#     for j in b:
#         if i == j:
#           print(i)

        # or
# a = [10,39,47,23,12,23]
# b = [10,27,35,35,60,12,35]

# c = []

# for i in a:
#     if i in b:
#         c.append(i)
# print(c)


## Sort a string without using sort()
# a = [10,39,47,23,12,23]
# for i in range(len(a)):
#     for j in range(i+1, len(a)):
#         if a[i] > a[j]:
#             a[i], a[j] = a[j],a[i]
   
               ##
# print(a)
#a = [100,244,12,40]
# a.extend(range(10,1001,100)
# a.sort(reverse=True)
# print(a)

               ##
#a = [100,244,12,40]
#print(a[::-1])

# for i in a:
#     print(i)
    
# for i in range(len(a)-1,-1,-1):
#     print(a[i])

        ### for palindrome number in list
# a = [100,244,12,59,10,40]
# b =[]

# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])

# if a == b:
#     print("palindromic list")
# else:
#     print("not a palindromic list")

# a = [10,24,12,10,12,24,10]
# v = len(a)-1
# for i in range(0,len(a)//2):
#    if a[i] == a[v]:
#       v = v - 1
#    else:
#       print("not a palindrome")
#       break
# else:
#    print("palindrome")
 
     
#a = [10,20,30,4,50]

## remove duplicate elements in a list
# a = [10,39,47,10,23,12,23]
# b = []

# for i in a:
#     if i not in b:
#         b.append(i)

# print(b)

       ## find len of list without len()
#a = [10,39,47,10,23,12,23]
# count = 0

# for i in a:
#     count += 1
# print("length is", count)

a = [10,24,12,10,12,24,10]
v = len(a)-1

for i in range(0,len(a)//2):
    if a[i] == a[v]:
        v = v -1

    else:
        print("not a palindrome number")

else:
    print("palindrome number")
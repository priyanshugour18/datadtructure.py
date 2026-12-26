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

# a = [10,24,12,10,12,24,10]          ***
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


         ## find the frequency of each elements in a LIST
# arr = [1,2,3,4,1,2,1]
# freq = {}
#                                        # using dictionary
# for i in arr:
#     if i in freq:
#         freq[i] += 1
#     else:
#         freq[i] = 1
# print(freq)

       # or
# a = [10,20,30,20,12,10]
# for i in a:
#     count = 0            # using two loops
#     for j in a:
#         if i == j:
#             count += 1
#     print(i, ":", count)

#               ## hard level
      ## rotate a list to the left by one position

# a = [10,20,30,40,50]

# temp = a[0]
# for i in range(len(a)-1):
#     a[i] = a[i+1]

# a[-1] = temp

# print(a)

      ## Rotate a list to the right by K position input[10,20,30,40,50]
          ## means last two elements move to the front output: [ 40,50,10,20,30]
# a = [10,20,30,40,50]
# k = 2                        ## increase the value of k if you want to move more elments
# for  i in range(k):
#     temp = a[-1]

#     for j in range(len(a)-1,0,-1):
#         a[j] = a[j-1]

#     a[0] = temp
# print(a)

     ## find all pair whose sum equals a given number   ***
# a = [7,5,12,3,23,15,8]

# target = int(input("enter target: "))

# for i in range(len(a)):
#     for j in range(i+1,len(a)):
#         if a[i] + a[j] == target:
#             print(a[i],a[j])    
#             print("pair of",target, "is =",a[i],"&",a[j],)
            
             
         ## palindrome number     ***
# a = [10,20,30,20,10]
# v = len(a)-1

# for i in range(len(a)//2):
#     if a[i] == a[v]:
#         v = v -1
#     else:
#         print("not a palindrome number")

# else:
#     print("palindrome number")

 
      ## find the third largest element in the list   ****
# a = [10,20,35,25,45,12]
# largest = -1
# second = -1
# third = -1

# for i in a:
#     if i > largest:
#         third = second
#         second = largest
#         largest = i
#     elif i > second and i < largest:
#         third = second 
#         second = i

#     elif i > third and i < second:
#         third = i

# print("the third latgest element is ", third)


        ## MErge two sorted lists into one soted list without sort()    ********
# a = [2,4,6,8]                                                          ******
# b = [1,3,5,7]

# c = []
# i = 0
# j = 0

# while i < len(a) and j < len(b):
#     if a[i] < b[j]:
#         c.append(a[i])
#         i += 1
#     else:
#         c.append(b[j])
#         j += 1

# while i < len(a):
#     c.append(a[i])
#     i += 1

# while j < len(b):
#     c.append(b[j])
#     j += 1

# print(c)

           ## merging of two list     ****
# a = [1,3,5,7]
# b = [2,4,6,8]

# c = []

# for i in range(len(a)):
#     c.append(a[i])

# for j in range(len(b)):
#     c.append(b[j])

# print(c)

     #or
# a = [1,3,5,7]
# b = [2,4,6,8]

# c = []

# for i in a:
#     c.append(i)

# for j in b:
#     c.append(j)

# print(c)


         ## Mean(average) of a list    *****
# a = [10,20,30,40]
# n = len(a)
# sum = 0

# for i in a:
#     sum += i
# print("mean is", sum/n)

             ##########    MOST IMP QUESTOINS

         ## higest multipliaction of a two number in a list   ****
# a = [2,4,5,6,3,9]
# product = 0

# for i in range(len(a)):
#     for j in range(i+1,len(a)):
#         if a[i] * a[j] > product:
#             product = a[i] * a[j]

# print("highest product is", product)        


         ## higest sum of a two number in a    *****
# a = [2,3,4,5,6,9]

# sum = 0

# for i in range(len(a)):
#     for j in range(i+1,len(a)):
#         if a[i] + a[j] > sum:
#             sum = a[i] + a[j]
# print("highest product is ", sum)

         ##  find missing number in a list
# a = [1,2,3,5,6]
# for i in range(1,len(a)+2):
#     if i not in a:
#         print("missing number is:", i)
#         break
  
       # or
# a = [1,2,3,5,6]

# n = len(a)+1
# total = n * (n + 1) //2

# s = 0
# for i in a:
#     s += i

# missing = total - s

# print(missing)


         ## find the first pair of elements in a list    ***
# a = [10,30,40,59,10,40]

# for i in range(len(a)):
#     for j in range(i+1, len(a)):
#         if a[i] == a[j]:
#             print(a[i])
#             break
#     else:
#         continue
#     break


          ## move all zero's to the end of the list  ***
# a = [0,1,0,3,12,0,5]
# result = []
# count = 0
# for i in a:
#     if i == 0:
#         count += 1
#     else:
#         result.append(i)

# for i in range(count):
#     result.append(0)

# print(result)


          ## in sorted manner zeros to the end
# a = [0,1,0,3,12,0,5]
# result = []
# count = 0
# for i in a:
#     if i == 0:
#         count += 1
#     else:
#         result.append(i)

# for i in range(len(result)):
#     for j in range(i+1,len(result)):
#         if result[i] > result[j]:
#             result[i],result[j] = result[j],result[i]

# for i in range(count):
#     result.append(0)

# print(result)


       ## find the first non repetitive element in the list
#a = [4,5,1,2,1,4,5,3]

# for i in a:
#     count = 0

#     for j in a:
#         if i == j:
#             count += 1

#     if count == 1:
#          print(i)
#          break

           
         ## rev a list without slice and rev()
# a = [10,20,30,40,50]

# rev = []

# for i in range(len(a)-1,-1,-1):
#     rev.append(a[i])

# print(rev)


     ##Q  find all pair whose sum equals a given number in list  *** already solved  306-316

            
        ## find the intersection of two lists without using slicing
# a = [2,4,6,8,10]
# b = [2,3,4,5,10]

# c = []

# for i in a:
#     if i in b and i not in c:
#         c.append(i)

# print(c)

a = [10,20,30,10,20,50]

b = [10,30,70,80,50]
c = []

for i in a:
    if i in b and i not in c:
        c.append(i)

print(c)
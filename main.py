#1.python program to create list of all even numbers and all odd number from the given list

list=[10,501,22,37,100,999,87,351]
x = []
y = []

#for loop
for num in list:
    if num % 2 == 0:
        x.append(num)
    else:
        y.append(num)

print("list:", list)
print("even numbers:",x)
print("odd numbers:",y)


#2.python program to create list of prime number

list =[10,501,22,37,100,999,87,351]
prime =[]
for i in list:
    c=0
    for j in range(1,i):
        if i%j==0:
            c+=1
    if c==1:
        prime.append(i)
print(prime)



#3.python program to list out the happy number from the given list

numbers= [10, 501, 22, 37, 100, 999, 87, 351]
def is_happy(n):
    seen = set()
    while n !=1 and n not in seen:
        seen.add(n)
        n = sum(int(digit) ** 2 for digit in str(n))
    return n == 1

happy_numbers = [num for num in numbers if is_happy(num)]

print(f"Happy Numbers: {happy_numbers}")
print(f"Happy Numbers Count: {len(happy_numbers)}")



#4.python program to find sum of first and last digit of an integer

def sum_first_last_digit(n):  # defining the function
    n_str = str(n)
    first_digit = int(n_str[0])
    last_digit = int(n_str[-1])
    return first_digit + last_digit

number = 89401
result = sum_first_last_digit(number)
print("Sum of first and last digit:", result)





#5.python progaram to find ways to make Rs.10

coins = [1, 2, 5, 10]
total = 10
def find_ways_to_make_change(coins, total):
    ways = [0] * (total + 1)
    ways[0] = 1

    for coin in coins:
        for i in range(coin, total + 1):
            ways[i] += ways[i - coin]

    return ways[total]

ways = find_ways_to_make_change(coins, total)
print("Ways to make Rs. 10:", ways)



#6.python program to find the duplicates in the lists

list1 = ["sunday","monday","tuesday"]
list2 = ["tuesday","wednesday","thursday"]
list3 = ["tuesday","friday","saturday"]
duplicates = set(list1) & set(list2) & set(list3)

print("Duplicates in the three lists:", duplicates)


#7.python program to find first non-repeating element

numbers = [8,9,4,0,1,1,4,9,8]
def first_non_repeating(nums):
    freq = {}
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    for num in nums:
        if freq[num] == 1:
            return num
    return None
result = first_non_repeating(numbers)
if result is not None:
    print("First non-repeating element:", result)



#8.python program to find the minimum element in a rated and sorted list

python_list = [0,10,20,30,40,50,60,70,80,90,100]
def find_minimum_ele_list(list_ele):
    if not list_ele:
        return None
    minimum_ele_in_list = list_ele[0]

    for ele in list_ele:
        if ele < minimum_ele_in_list:
            minimum_ele_in_list = ele
    return minimum_ele_in_list
print("minimum ele in list:", (find_minimum_ele_list(python_list)))




#9. python program to find triplet

nums = [10, 20, 30, 9]
target_sum = 59
def find_triplet_with_sum(nums, target_sum):
    nums.sort()
    n = len(nums)

    for i in range(n - 2):
        left, right = i + 1, n - 1
        while left < right:
            current_sum = nums[i] + nums[left] + nums[right]
            if current_sum == target_sum:
                return (nums[i], nums[left], nums[right])
            elif current_sum < target_sum:
                left += 1
            else:
                right -= 1
    return None
result = find_triplet_with_sum(nums, target_sum)
print("Triplet with sum equal to", target_sum, ":", result)




#10. python program to find sub-list

numbers_list = [4, 2, -3, 1, 6]
def has_zero_sum_sublist(numbers):
    n = len(numbers)

    for start in range(n):
        current_sum = 0
        for end in range(start, n):
            current_sum += numbers[end]
            if current_sum == 0:
                print(f"Zero sum sublist found: {numbers[start:end + 1]}")
                return True, numbers[start:end + 1]

    print("No zero sum sublist found")
    return False, None
print(f"List: {numbers_list}")
found, sublist = has_zero_sum_sublist(numbers_list)

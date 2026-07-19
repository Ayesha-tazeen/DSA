def two_numbers(target,numbers):
    left=0
    right=len(numbers)-1
    while left<right:
        total=numbers[left]+numbers[right]
        if total==target:
            return numbers[left],numbers[right]
        elif total> target:
            right=right-1
        else :
            left=left - 1

    return []

numbers=[1,3,4,5,6,7,8,11]
print(two_numbers(15,numbers))

   
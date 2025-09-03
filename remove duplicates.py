# my solution

s=[1,2,3,3,4,4,4,4,44,5]

def removeDuplicates(nums):
    if not nums:
        return 0

    d = []
    for i in nums:
        if i not in d:
            d.append(i)


    for i in range(len(d)):
        nums[i] = d[i]
    print(len(d))
    print(nums)
#     # leetcode will automatically check the list there is no need to return it
#     return len(d)

# removeDuplicates(s)



# best solution


# def removeDuplicates(nums):
    # if not nums:
    #     return 0

    # unique = 0
    # for i in range(1, len(nums)):
    #     if nums[i] != nums[unique]:
    #         unique += 1
    #         nums[unique] = nums[i]
    
    # return unique + 1
removeDuplicates(s)
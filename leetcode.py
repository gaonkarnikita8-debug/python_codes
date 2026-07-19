class Solution:
    # def twoSum(self, nums, target):
    #    for i in range(len(nums)):
    #         for j in range(i+1, len(nums)):
    #             if nums[j] == target - nums[i]:
    #                 return [i, j]

    # for i in range(1, 5):
    #     print(i,end = "")
    
#     def fizzBuzz(n):
#         answer = []
#         for i in range(1,n+1):
#             if i%3 == 0:
#                 answer.append('Fizz')
#             elif i%5 == 0:
#                 answer.append('Buzz')
#             elif i%3 == 0 and i%5 == 0:
#                 answer.append('FizzBuzz')
#             else:
#                 answer.append(i)
#         print(answer) 

# Solution.fizzBuzz(5)
#     def concatarray(nums):
#         ans = []
#         ans = nums + nums
#         print(ans)

# Solution.concatarray([1,2,1])

#     def last_word(s):
#         splitted_text = s.split(" ")

#         for i in splitted_text:
#             answer = i
#         print(answer)


# Solution.last_word("Hello World Good morning")
    
#     def array_duplicate(nums):
#         output = False
#         for i in nums:
#             x = nums.count(i)
#             if x>1:
#                 output = True
#         print(output)    

#         # x = nums.count(4)
#         # print(x)

# Solution.array_duplicate([1,9,6,1,4])

# my_phrase = "Hello"
# x = dir(my_phrase)
# print(x)
    
#     def anagram_phrase(s, t):
#         phrase1 = []
#         phrase1 = s
#         phrase2 = []
#         phrase2 = t
#         output = []
#         x = len(s)
#         y = len(t)
#         if x == y:
#             phrase1 = sorted(phrase1)
#             phrase2 = sorted(phrase2)
#             if phrase1 == phrase2:
#                 print(True)
#             else:
#                 print(False)
#         else:
#             print(False)

# Solution.anagram_phrase("anagrai", "nagarak")

#     def majority_element(nums):
#         n = len(nums)
#         numss = []
#         numss = nums
#         index_output = []
#         max = 0
#         for i in numss:
#             if numss.count(i)>max :
#                 max = numss.count(i)
#                 index_output = i

#         print(index_output)



# Solution.majority_element([6,3,2,2,6,2])

#     def palindrome_phrase(s):
#         x = []
#         x = s
#         symbols = ['!@#$%^&*()_-+=1234567890']
        
#         print(s.reverse())
        

# Solution.palindrome_phrase(["A","N","A","N","A"])

#     def reversestring(s):
#         s.reverse()
#         print(s)

# Solution.reversestring(["h","e","l","l","o"])

    def palindrome_sentence(s):
        x = []
       
        x = s.split()
        x.reverse()
        for i in x:
        
            print(i, end = ' ')
Solution.palindrome_sentence("the sky is blue")
# Given an array nums of size n, return the majority element.

# The majority element is the element that appears more than ⌊n / 2⌋ times.
# You may assume that the majority element always exists in the array.

# Test examples
# majority_element([3,2,3]) == 3
# majority_element([3,2,2,1,2,1,1,2,2,2,3]) == 2


def majority_element(elem_list: list) -> int:
    elements = dict.fromkeys(elem_list,0)
    for element in elements:
        for e in elem_list:
            elements[e] +=1
    return max(elements, key=elements.get)
    #pass


s = [3,2,2,1,2,1,1,2,2,2,3] 
result = majority_element(s)
print(result)
# s = # 1, 2, 3, 4, 5
# result = majority_element(s)

# print(result)
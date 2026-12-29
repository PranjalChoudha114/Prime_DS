# ============================================================
# QUESTION: Find the Mirror Exception
# ============================================================
# Given an integer array nums, an integer is a Mirror Exception
# if reversing its digits (ignoring leading zeros) produces
# an integer that is not present in nums.
#
# Return the original value of the Mirror Exception,
# or -1 if no Mirror Exception exists.
#
# It is guaranteed that at most one distinct value is
# a Mirror Exception, even if it appears multiple times.
#
# Example 1:
# Input: nums = [19, 18, 18, 18, 91]
# Output: 18
#
# Example 2:
# Input: nums = [7]
# Output: -1
#
# Constraints:
# 1 <= len(nums) <= 100
# 1 <= nums[i] <= 100
# ============================================================


def findMirrorException(nums):

    # Remove duplicates and enable faster membership checking.
    seen = set(nums)

    for n in seen:

        # Reverse the digits and convert back to an integer.
        reverse = int(str(n)[::-1])

        # Return the original number if its reverse is absent.
        if reverse not in seen:
            return n

    # No Mirror Exception found.
    return -1


# Taking multiple integers as input in a single line.
nums = list(map(int, input("Enter numbers: ").split()))

# Function call and display the result.
print("Mirror Exception:", findMirrorException(nums))
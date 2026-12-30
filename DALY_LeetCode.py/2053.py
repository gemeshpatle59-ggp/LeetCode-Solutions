"""

A distinct string is a string that is present only once in an array.
Given an array of strings arr, and an integer k, return the kth distinct string present in arr. If there are fewer than k distinct strings, return an empty string "".
Note that the strings are considered in the order in which they appear in the array.
Example 1:
Input: arr = ["d", "b", "c", "b", "c", "a"], 
k= 2
e. :indpno
Explanation:
The only distinct strings in arr are "d" and "a".
แP။
appears 1st, so it is the 1st distinct string.
"а"appears 2nd, so it is the 2nd
distinct string.
Since k== 2, "a" is returned.
Example 2:
Input: arr=["ааа", "aа", "a"],k= 1
Output: "aaa"
Explanation:
All strings in arr are distinct, so the
15t string "aaa" is returned.
Example 3:
Input: arr = ["a", "b", "a"],k=3
:7ndino
Explanation:
The only distinct string is"b". Since
there are fewer than 3 distinct
แ။
strings, we return an empty string
Constraints:
1<=k<= arr.length<= 1000
1<= arr[i].length<=5
arr[i] consists of lowercase English letters.


"""
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:

        hash_map = {}

        for i in arr:
            if i in hash_map:
                hash_map[i] += 1
            else:
                hash_map[i] = 1

        count = 0

        for i in arr:
            if hash_map[i] == 1:
                count += 1

                if count == k:
                    return i

        return ""


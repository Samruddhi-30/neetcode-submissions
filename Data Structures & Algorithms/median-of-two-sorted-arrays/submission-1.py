class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        arr = sorted(nums1 + nums2)
        if len(arr)%2 != 0 :
            med = int(((len(arr)))/2)
            return arr[med]
        
        else :
            med = int(((len(arr)))/2)-1
            return ((arr[med]+arr[med+1])/2)
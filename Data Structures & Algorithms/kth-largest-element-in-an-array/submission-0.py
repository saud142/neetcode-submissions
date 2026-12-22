class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = nums[:k]
        def heapifydown(i):
            while True:
                smallest = i
                left = 2*i + 1
                right = 2*i + 2
                
                if left < len(heap) and heap[left] < heap[smallest]:
                    smallest = left
                if right < len(heap) and heap[right] < heap[smallest]:
                    smallest = right
                if smallest == i:
                    break
                heap[i],heap[smallest] = heap[smallest],heap[i]
                i = smallest
        for i in range(len(heap)//2-1,-1,-1):
            heapifydown(i)
        for num in nums[k:]:
            if num >heap[0]:
                heap[0] = num
                heapifydown(0)
        return heap[0]   


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        result = []
        for x,y in points:
            distance = x*x + y*y
            heap.append([distance,x,y])

        def heapifydown(i):
            while i<len(heap):
                smallest = i
                left = 2*i+1
                right = 2*i + 2
                if left < len(heap) and heap[left][0] < heap[smallest][0]:
                    smallest = left
                if right < len(heap) and heap[right][0] < heap[smallest][0]:
                    smallest = right
                if smallest == i:
                    break
                heap[i],heap[smallest] = heap[smallest],heap[i]
                i = smallest        
        for i in range(len(heap)//2-1,-1,-1):
            heapifydown(i)
        for i in range (k):
            distance,x,y = heap[0]
            result.append([x,y])
            heap[0] = heap[-1]
            heap.pop()
            heapifydown(0)
        return result    


"""
UNDERSTAND: Schedule tasks to be done in minimum cycles in any order, identical tasks need to rest n cycles
I: Tasks str array, int n
O: Int cycles
E: All identical tasks -> n idle each task

MATCH: Array processing, priority queue

PLAN: Process each task, if identical add n to the running count

Using a hashmap, we process the frequency of each task
Use a priority heap queue to find the highest frequency tasks, and let it be done first

"""

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # each task 1 unit time
        # minimize idle time

        count = Counter(tasks)
        maxHeap = [-cnt for cnt in count.values()]
        heapq.heapify(maxHeap)

        time = 0
        q = deque() # pairs of [-cnt, idleTime]

        while maxHeap or q:
            time += 1

            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap)
                if cnt:
                    q.append([cnt, time + n])
            
            if q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        return time
                
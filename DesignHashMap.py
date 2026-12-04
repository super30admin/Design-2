
# Approach:
# I created a list of buckets and used the modulo operator to find where each key should go.
# Each bucket stores key-value pairs, so multiple keys can be stored in the same bucket if they have the same index.
# I loop through the bucket to find, update, or remove a key.

class MyHashMap:

    def __init__(self):
        self.size = 1000
        self.buckets = [[] for _ in range(self.size)]

    def put(self, key: int, value: int) -> None:
        index = key % self.size
        bucket = self.buckets[index]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))

    def get(self, key: int) -> int:
        index = key % self.size

        for k, v in self.buckets[index]:
            if k == key:
                return v

        return -1

    def remove(self, key: int) -> None:
        index = key % self.size
        bucket = self.buckets[index]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)
                return


# Time Complexity:
# put(): O(1) average, O(n) worst case
# get(): O(1) average, O(n) worst case
# remove(): O(1) average, O(n) worst case

# Space Complexity: O(n + 1000)
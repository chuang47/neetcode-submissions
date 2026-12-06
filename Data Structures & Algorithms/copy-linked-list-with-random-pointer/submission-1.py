"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head):
        if not head:
            return None

        clones = {None: None}          # so clones[None] is safe
        curr = head
        while curr:                    # pass 1: make every clone, no links
            clones[curr] = Node(curr.val)
            curr = curr.next

        curr = head
        while curr:                    # pass 2: link next and random
            clones[curr].next = clones[curr.next]
            clones[curr].random = clones[curr.random]
            curr = curr.next

        return clones[head]
            
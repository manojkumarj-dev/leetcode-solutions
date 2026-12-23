class Solution(object):
    def sortList(self, head):

        if not head or not head.next:
            return head

        # Find middle
        slow = head
        fast = head
        prev = None

        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        # Split the list
        prev.next = None

        # Sort both halves
        left = self.sortList(head)
        right = self.sortList(slow)

        # Merge both sorted halves
        return self.merge(left, right)

    def merge(self, list1, list2):

        dummy = ListNode(0)
        current = dummy

        while list1 and list2:

            if list1.val < list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next

            current = current.next

        if list1:
            current.next = list1

        if list2:
            current.next = list2

        return dummy.next
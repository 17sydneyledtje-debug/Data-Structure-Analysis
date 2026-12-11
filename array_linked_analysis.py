import sys
import random
import time

class ArrayList:
    def __init__(self):
        self.data = []
    def append(self, element):
        self.data.append(element)
    def size(self):
        return len(self.data)
    def insert(self, i, element):
        self.data.insert(i, element)
    def get(self, i):
        return self.data[i]
    
class LinkedNode():
    def __init__ (self, element, next=None):
        self.data = element
        self.next = None
    def getData(self):
        return self.data
    def getNext(self):
        return self.next
    def setData(self, newdata):
        self.data = newdata
    def setNext(self, newnext):
        self.next = newnext


class LinkedList(object):
    def __init__(self):
        self.head = None
    def get(self, i):
        current = self.head
        for count in range(i):
            current = current.next
        return current.data
    def append(self, element):
        newNode = LinkedNode(element)

        if self.head is None:
            self.head = newNode
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = newNode
    def insert(self, i, element):
        newNode = LinkedNode(element)

        if i ==0:
            newNode.next = self.head
            self.head = newNode
        else:
            current = self.head

            for count in range(i-1):
                current = current.next

            newNode.next = current.next
            current.next = newNode  
    def size(self): 
        current = self.head
        count = 0

        while current is not None:
            count += 1
            current = current.next
        return count


    
    
def merge_sorted(list1, list2, list3):
    size_a = list1.size()
    size_b = list2.size()
    index_a = 0
    index_b = 0
    if isinstance(list1, LinkedList):
        current_a = list1.head

    if isinstance(list2, LinkedList):
        current_b = list2.head
    last_node = None
    def add_to_result(value):
        nonlocal last_node

        if isinstance(list3, ArrayList):
            list3.append(value)
        else:
            new_node = LinkedNode(value)

            if last_node is None:
                list3.head = new_node
            else:
                last_node.next = new_node

            last_node = new_node
    while index_a < size_a and index_b < size_b:
        if isinstance(list1, LinkedList):
            value_a = current_a.data
        else:
            value_a = list1.get(index_a)
        if isinstance(list2, LinkedList):
            value_b = current_b.data
        else:
            value_b = list2.get(index_b)
        if value_a < value_b:
            add_to_result(value_a)
            index_a += 1

            if isinstance(list1, LinkedList):
                current_a = current_a.next

        else:
            add_to_result(value_b)
            index_b += 1

            if isinstance(list2, LinkedList):
                current_b = current_b.next
    while index_a < size_a:

        if isinstance(list1, LinkedList):
            value_a = current_a.data
            current_a = current_a.next
        else:
            value_a = list1.get(index_a)

        add_to_result(value_a)
        index_a += 1
    while index_b < size_b:

        if isinstance(list2, LinkedList):
            value_b = current_b.data
            current_b = current_b.next
        else:
            value_b = list2.get(index_b)

        add_to_result(value_b)
        index_b += 1




if __name__ =="__main__":
    random_numbers_1 = [random.randint(-10000, 10000) for _ in range(100000)]
    random_numbers_2 = [random.randint(-10000, 10000) for _ in range(100000)]

    random_numbers_1.sort()
    random_numbers_2.sort()

    my_list01 = ArrayList()
    my_list02 = ArrayList()
    my_list03 = ArrayList()

    my_linked01 = LinkedList()
    my_linked02 = LinkedList()
    my_linked03 = LinkedList()

    for number in random_numbers_1:
        my_list01.append(number)
    for number in random_numbers_2:
        my_list02.append(number)

    for number in reversed(random_numbers_1):
        my_linked01.insert(0, number)
    for number in reversed(random_numbers_2):
        my_linked02.insert(0, number)


    start = time.perf_counter_ns()
    merge_sorted(my_list01, my_list02, my_list03)
    end = time.perf_counter_ns()
    totalTime = (end - start)/1e9

    start = time.perf_counter_ns()
    merge_sorted(my_linked01, my_linked02, my_linked03)
    end = time.perf_counter_ns()
    totalTime_linked = (end - start)/1e9

    print("ArrayList:", totalTime, "seconds")

    print("Linked List:", totalTime_linked,"seconds")
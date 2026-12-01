class Node:
  def __init__(self,data):
    self.data=data
    self.next=None
class LinkedList:
  def __init__(self):
    self.head=None
  def count_nodes(self):
    count=0
    temp=self.head
    while temp is not None:
      count+=1
      temp=temp.next
    return count
ll=LinkedList()
n1=Node(10)
n2=Node(20)
n3=Node(30)
ll.head=n1
n1.next=n2
n2.next=n3
print("total nodes = ",ll.count_nodes())

#o/p= total nodes =  3
#time comp=o(n)
#spacr comp=o(1)

class Node:
  def __init__(self,data):
    self.data=data
    self.next=None
class LinkedList:
  def __init__(self):
    self.head=None
  def display(self):
    temp=self.head
    while temp is not None:
      print(temp.data,end='->')
      temp=temp.next
    print('none')
ll=LinkedList()
n1=Node(10)
n2=Node(20)
n3=Node(30)
ll.head=n1
n1.next=n2
n2.next=n3
ll.display()

#o/p=10->20->30->none

#time comp=o(n)
#space comp=o(n)

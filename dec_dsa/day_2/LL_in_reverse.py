class Node:
  def __init__(self,data):
    self.data=data
    self.next=None
class LinkedList:
  def __init__(self):
    self.head=None
  def insertion_at_end(self,data):
    new_node=Node(data)
    if self.head is None:
      self.head=new_node
      return
    temp=self.head
    while temp.next is not None:
      temp=temp.next
    temp.next=new_node
  def print_reverse(self,temp):
    if temp is None:
      return
    self.print_reverse(temp.next)
    print(temp.data)
  def display(self):
    temp=self.head
    while temp is not None:
      print(temp.data,end="->")
      temp=temp.next
    print("none")
ll=LinkedList()
ll.insertion_at_end(10)
ll.insertion_at_end(20)
ll.insertion_at_end(30)
ll.insertion_at_end(40)
print("Original Linked List:")
ll.display()
print("Linked List in Reverse:")
ll.print_reverse(ll.head)

#o/p=
#Original Linked List:
#10->20->30->40->none
#Linked List in Reverse:
#40
#30
#20
#10

#timp comp= o(n)
#space comp=o(n)

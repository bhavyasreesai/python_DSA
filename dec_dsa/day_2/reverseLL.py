class Node :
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
    temp = self.head
    while temp.next is not None:
      temp=temp.next
    temp.next=new_node
  def reverse(self):
    prev=None
    current=self.head
    while current is not None:
      next_node=current.next
      current.next=prev
      prev=current
      current=next_node
    self.head=prev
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
print("befor reverse")
ll.display()
ll.reverse()
print("after reverse")
ll.display()

#o/p=
#befor reverse
#10->20->30->40->none
#after reverse
#40->30->20->10->none

#time comp=o(n)
#space comp=o(1)

















    

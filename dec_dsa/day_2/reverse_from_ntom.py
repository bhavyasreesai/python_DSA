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
  def reverse_between (self,m,n):
      if self.head is None or m==n:
        return
      dummy=Node(0)
      dummy.next=self.head
      prev=dummy
      for i in range(m-1):
        prev=prev.next
      current=prev.next
      for i in range(n-m):
        next_node=current.next
        current.next=next_node.next
        next_node.next=prev.next
        prev.next=next_node
      self.head=dummy.next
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
ll.insertion_at_end(50)
print("befor reverse")
ll.display()
ll.reverse_between(2,4)
print("after reverse")
ll.display()

#o/p=
#befor reverse
#10->20->30->40->50->none
#after reverse
#10->40->30->20->50->none

#time comp=o(n)
#space comp=o(1)

















    

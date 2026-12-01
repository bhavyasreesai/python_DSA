class Node:
  def __init__(self,data):
    self.data=data
    self.next=None
class LinkedList:
  def __init__(self):
    self.head=None
  def insertion_at_head(self,data):
    new_node=Node(data)
    new_node.next=self.head
    self.head=new_node
  def display(self):
    temp=self.head
    while temp is not None:
      print('Data: ',temp.data)
      if temp.next is not None:
        print("Next address: ",id(temp.next))
      else:
        print("Next address: None")
      temp=temp.next
ll=LinkedList()
ll.insertion_at_head(30)
ll.insertion_at_head(20)
ll.insertion_at_head(10)
ll.display()

#o/p:
#Data:  10
#Next address:  133066887373712
#Data:  20
#Next address:  133066887373472
#Data:  30
#Next address: None

#timp comp-o(1)
#space comp-o(1)

#include <iostream>
using namespace std;

class node{
public:
   int data;
   node* next;

   node (int n){
      this->data = n;
      this->next = NULL;
   }
};

int printll(node* head){
   int n=0;
   node* temp = head;
   while(temp != NULL)
   {
      cout << temp->data << " ";
      temp = temp->next;
      n++;
   }
   cout << endl;
   return n; //returns the length of the linkedlist
}

node* insertAtHead(node* head, int num){
   node* temp = new node(num);
   temp->next = head;
   return temp;
}

int main()
{
   node* head = new node(6);
   node* second = new node (5);
   node* third = new node (4);
   node* fourth = new node(11);

   head->next = second;
   second->next = third;
   third->next = fourth;

   // 6 -> 5 -> 4 -> 11
   printll(head);

   //insert at head
   head = insertAtHead(head, 3);
   printll(head);
}
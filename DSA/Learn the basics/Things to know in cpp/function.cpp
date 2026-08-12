#include <iostream>
using namespace std;

// void modify(int n)
// {
//    n++;
// }

void modify(char c)
{
   c='a';
}

void modify(string s)
{
   s="okay";
}

void modify(int ar[], int n)
{
   ar[0]=0;
}

//pass by reference
void modify (int &n) //use '&'
{
   n+=2;
}

int main()
{
   int n=5;    //pass by value
   char c='m'; //pass by value
   string s="hello"; //pass by value
   int ar[] = {1, 2, 3, 4};   //pass by reference (default)
   
   modify(n);
   modify(c);
   modify(s);
   modify(ar, 4);

   cout << n << " "
        << c << " "
        << s << endl;
   for(int i=0; i<4; i++){
      cout << ar[i] << " ";
   }
   return 0;
}

/*
   PASS BY VALUE
      deep copy
      # works for primitive data type

   PASS BY REFERENCE
      shallow copy
      - helpful for returning multiple values from function
      # works for secondary data type as well
      # for primitives, explicit usage of '&' helps

*/
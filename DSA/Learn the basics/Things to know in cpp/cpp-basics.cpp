#include <iostream>
using namespace std;

int main()
{
   int ar[4];

   string s="hello";
   string t=s; //deep copy (not shallow copy)
   
   t="nice";
   cout << s << endl;
   cout << (t==s) << endl;
}

/*
   Array
      is collection of homogenous data
      num, string, boolean, character, obj

   String

*/
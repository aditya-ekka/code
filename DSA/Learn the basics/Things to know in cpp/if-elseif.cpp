#include <iostream>
using namespace std;
int main()
{
   int n=65;

   if(n>80){
      cout << "A grade\n";
   }else if(n>70){
      cout << "B grade\n";
   }else if(n>60){
      cout << "C grade\n";
   }else{
      cout << "FAILED\n";
   }
}
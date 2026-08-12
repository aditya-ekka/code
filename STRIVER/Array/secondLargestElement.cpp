#include <iostream>
using namespace std;
int main()
{
   int n;
   cin >> n;
   int ar[n];
   for(int i=0;i<n; i++){
      cin >> ar[i];
   }

   int largestElement=0, secondLargestElement=0;
   for(int i=0; i<n; i++){
      if(ar[i] > largestElement){
         largestElement = ar[i];
      }
   }
   for(int i=0; i<n; i++){
      if(ar[i]>secondLargestElement && ar[i] != largestElement){
         secondLargestElement = ar[i];
      }
   }

   cout << secondLargestElement;
}
#include <iostream>
using namespace std;
int main()
{
   int n;
   cin >> n;
   printf("Hii");
   cout << "Hii" << endl;
}

/*
   \n    faster, inserts a new line
   endl  slower, inserts new line and flushes buffer

   # INTERACTIVE PROBLEM
      Three ways to FLUSH :-
      
      cout << x << endl;
      cout << x << flush;
      cout.flush();  //force flush entire stream

   # FAST I/O
      ios::sync_with_stdio(false);
      cin.tie(nullptr);



*/
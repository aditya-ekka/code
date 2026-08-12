#include <iostream>
#include <vector>
using namespace std;

int majorityElement(vector<int>& nums) {
      int count=0, element=nums[0];
      for(int i=0; i<nums.size(); i++){
         if(count==0){
               element = nums[i];
               count++;
               // cout << 1 << endl;
         }else{
               if(element == nums[i]){
                  count++;
                  // cout << 2 << endl;
               }else{
                  count--;
                  // cout << 3 << endl;
               }
         }
      }
      // cout << element << " " << count << endl;
      return element;
}

int main()
{
   vector<int> nums = {6, 5, 5};
   majorityElement(nums);
}
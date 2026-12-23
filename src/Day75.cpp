#include <iostream>
#include <queue>

using namespace std;

int main() {
    priority_queue<
        int,
        vector<int>,
        greater<int>
    >pq;

    vector <int> a= {7,1,3,8,4,9};
    int k = 3;
    for (int x : a){
        pq.push(x);

        if (pq.size() > 3){
            pq.pop();
        }
    }
    cout << pq.top();

    return 0;
}
// adjacency matrix representation
#include <iostream>
#include <vector>
#include <queue> 

using namespace std;

void BFS(int start,vector<vector<int>>& adj){
    int v = adj.size();
    vector<bool> visited(v,false);
    queue<int>q;
    visited[start]=true;
    q.push(start);
    while (!q.empty()){
        int node = q.front();
        q.pop();
        cout<<node <<" ";
        for (int neighbour : adj[node]){
            if (!visited[neighbour]){
                visited[neighbour]=true;
                q.push(neighbour);
            }
        }
    }
}
struct Edge {
    int u;
    int v;
    int weight;
};
int main(){
    int v=4;
    vector<vector<int>> adj(
        v,vector<int>(v,0)
    );
    vector <pair<int,int>>edges= {
        {0,1},
        {0,2},
        {1,3},
        {2,3}
    };
    for (auto [u,v] : edges){
        adj[u][v]=1;
        adj[v][u]=1;
    }
    for(int i=0;i<v;i++){
        for (int j=0;j<v;j++){
            cout<<adj[i][j]<<" ";
        }
        cout<<'\n';
    }
    // adjacency list reprsentation
    int v1=4;
    vector<vector<int>>adj1(v1);
    vector<pair<int,int>>edges1={
        {0,1},
        {0,2},
        {1,3},
        {2,3}
    };
    for ( auto[u1,v1] : edges1 ){
        adj1[u1].push_back(v1);
        adj1[v1].push_back(u1);
    }
    for (int i=0 ; i<v1; ++i){
        cout << i << " -> ";
        for (int neighbour : adj1[i] ){
            cout << neighbour << " ";
        } 
        cout << '\n';
    }
    // edge list representation
    int v2 = 5;
    vector<Edge> edges2= {
        {0,1,5},
        {0,2,8},
        {1,2,2},
        {1,3,6},
        {2,4,4},
        {3,4,7},
    };
    for (const auto& e : edges2){
        cout << e.u << " "
        << e.v << " "
        << e.weight << '\n';
    }
    // introduction to breatdh first search
    int v3=6;
    vector<vector<int>>adj2(v3);
    adj2[0] = {1, 2};
    adj2[1] = {0, 3, 4};
    adj2[2] = {0, 5};
    adj2[3] = {1};
    adj2[4] = {1};
    adj2[5] = {2};
    BFS(0,adj2);
    
    return 0;
}
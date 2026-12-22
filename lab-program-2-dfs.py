def dfs(graph,reward,start):
    stack =[start]
    visited = set ()
    total =0
    while stack :
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            total=total+reward[node]
            print("Visited: ",node,"Reward: ",reward[node],"Total: ",total )
            for n in reversed(graph[node]):
                if n not in visited:
                    stack.append(n)
    return total
graph = {"A":["B","C"],"B":["D"],"C":[],"D":[]}
reward ={"A":0,"B":5,"C":3,"D":10}
print("Total rewards collected",dfs(graph,reward,"A"))
    

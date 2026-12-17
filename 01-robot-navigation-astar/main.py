from heapq import heappush, heappop
from itertools import count

def astar(grid, start, goal, heuristic=True):
    if not grid or not grid[0] or any(len(row)!=len(grid[0]) for row in grid):
        raise ValueError("Grille rectangulaire non vide requise")
    h,w=len(grid),len(grid[0])
    def valid(p):
        x,y=p
        return 0<=x<w and 0<=y<h and grid[y][x]!='#'
    if not valid(start) or not valid(goal):
        raise ValueError("Départ ou arrivée invalide")
    def distance(p):
        return (abs(p[0]-goal[0])+abs(p[1]-goal[1])) if heuristic else 0
    order=count(); queue=[]; costs={start:0}; parents={}; explored=0
    heappush(queue,(distance(start),next(order),0,start))
    while queue:
        _,_,cost,p=heappop(queue)
        if cost!=costs[p]: continue
        explored+=1
        if p==goal:
            path=[p]
            while p in parents:
                p=parents[p]; path.append(p)
            return path[::-1],explored
        x,y=p
        for q in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
            if valid(q) and cost+1<costs.get(q,float('inf')):
                costs[q]=cost+1; parents[q]=p
                heappush(queue,(cost+1+distance(q),next(order),cost+1,q))
    return [],explored

def main():
    grid=["........", ".#####..", ".....#..", ".###.#..", "........"]
    start,goal=(0,0),(7,4)
    path,visits=astar(grid,start,goal)
    for y,row in enumerate(grid):
        print(''.join('S' if (x,y)==start else 'G' if (x,y)==goal else '*' if (x,y) in path else c for x,c in enumerate(row)))
    print(f"Distance : {len(path)-1}, cases explorées : {visits}")
    print(f"Dijkstra : {astar(grid,start,goal,False)[1]} cases explorées")

if __name__=='__main__': main()

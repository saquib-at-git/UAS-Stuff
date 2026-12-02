import cv2, numpy as np, math, heapq, itertools
img=cv2.imread("UAS/Round2/IMG-20260831-WA0026.jpg")
hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)

#RECOGNIZING START AND END POINT
orange = cv2.inRange(hsv, np.array([10, 222, 233]), np.array([15, 255, 255]))
ostart, _= cv2.findContours(orange, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
maxostart= max(ostart, key= cv2.contourArea)

purple = cv2.inRange(hsv, np.array([137, 135, 225]), np.array([145, 255, 255]))
pend, _= cv2.findContours(purple, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
maxpend= max(pend, key= cv2.contourArea)

(x,y), rs= cv2.minEnclosingCircle(maxostart)
start= (int(x),int(y))
# rs=int(rs)+2
(x,y), re= cv2.minEnclosingCircle(maxpend)
end= (int(x),int(y))
# re=int(re)+2



#casualty DETECTION
red1 = cv2.inRange(hsv, np.array([0, 229, 229]), np.array([3, 255, 255]))
red2 = cv2.inRange(hsv, np.array([170, 217, 217]), np.array([179, 255, 255]))
red = red1 | red2
yellow = cv2.inRange(hsv, np.array([22, 155, 229]), np.array([30, 255, 255]))
white= cv2.inRange(hsv, np.array([0, 0, 242]), np.array([179, 5, 255]))

def casualty_count(inp,severity):
    contours, _= cv2.findContours(inp, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    l= []
    for contour in contours:
        epsilon= 0.02*cv2.arcLength(contour,True)
        approx= cv2.approxPolyDP(contour,epsilon, True)
        corners= len(approx)
        match corners:
            case 4:
                age= 2
            case 6 | 7 | 8:
                age=3
            case _:
                age=1
        
        c,_= cv2.minEnclosingCircle(approx)
        l.append((int(c[0]),int(c[1]),age,severity,age*severity))
    return l

casualty= casualty_count(red,3)
casualty+= casualty_count(yellow,2)
casualty+= casualty_count(white,1)


#OBSTACLES
nontraverse= cv2.inRange(hsv, np.array([129, 229, 229]), np.array([132, 255, 255]))
wall= cv2.inRange(hsv, np.array([0, 0, 0]), np.array([179, 255, 12]))
obstacle= nontraverse | wall
# close JPEG speckle on obstacle edges, then grow obstacles so the rover keeps a safe distance from them
CLEARANCE= 12
obstacle= cv2.morphologyEx(obstacle, cv2.MORPH_CLOSE, np.ones((5,5),np.uint8))
safe= cv2.dilate(obstacle, cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*CLEARANCE+1,2*CLEARANCE+1)))
# never let the inflation swallow the start, end or a casualty
for p in [start, end]+[t[:2] for t in casualty]:
    cv2.circle(safe, p, CLEARANCE, 0, -1)


#PATH WORKING
def astar(obstacle_mask, start, goal):
    H, W = obstacle_mask.shape
    sx, sy = start
    gx, gy = goal
    
    heap = [(math.hypot(gx - sx, gy - sy), 0.0, sx, sy)]
    g_score = np.full((H, W), np.inf, dtype=np.float64)
    parent = np.full((H, W, 2), -1, dtype=np.int32)
    g_score[sy, sx] = 0.0
    
    neighbors = [
        (-1, -1, math.sqrt(2.0)), (0, -1, 1.0), (1, -1, math.sqrt(2.0)),
        (-1, 0, 1.0),                           (1, 0, 1.0),
        (-1, 1, math.sqrt(2.0)),  (0, 1, 1.0),  (1, 1, math.sqrt(2.0)),
    ]
    while heap:
        f, current_g, x, y = heapq.heappop(heap)
        
        if current_g > float(g_score[y, x]):
            continue
        
        if (x, y) == (gx, gy):
            path = []
            while (x, y) != (sx, sy):
                path.append((x, y))
                px, py = parent[y, x]
                x, y = int(px), int(py)
            path.append((sx, sy))
            path.reverse()
            return path
        
        for dx, dy, step_cost in neighbors:
            nx, ny = x + dx, y + dy
            if not (0 <= nx < W and 0 <= ny < H):
                continue
            if obstacle_mask[ny, nx] == 255:
                continue
            new_g = current_g + step_cost
            if new_g < float(g_score[ny, nx]):
                g_score[ny, nx] = new_g
                parent[ny, nx] = (x, y)
                h = math.hypot(gx - nx, gy - ny)
                heapq.heappush(heap, (new_g + h, new_g, nx, ny))

def line_of_sight(mask, p, q):
    n= max(abs(q[0]-p[0]), abs(q[1]-p[1]))+1
    xs= np.linspace(p[0], q[0], n).round().astype(int)
    ys= np.linspace(p[1], q[1], n).round().astype(int)
    return not mask[ys, xs].any()

def smooth(mask, path):
    # string pulling: skip ahead to the farthest point still visible in a straight line
    pts= [path[0]]
    i= 0
    while i < len(path)-1:
        j= i+1
        while j+1 < len(path) and line_of_sight(mask, path[i], path[j+1]):
            j+= 1
        pts.append(path[j])
        i= j
    return pts

def densify(pts):
    # turn waypoints back into a pixel-by-pixel path
    dense= [pts[0]]
    for p, q in zip(pts, pts[1:]):
        n= max(abs(q[0]-p[0]), abs(q[1]-p[1]))
        for t in range(1, n+1):
            dense.append((round(p[0]+(q[0]-p[0])*t/n), round(p[1]+(q[1]-p[1])*t/n)))
    return dense

def shortest_route(start, end, coords, obs):
    stops= [start]+list(coords)+[end]
    legs= {}
    def leg(a, b):
        # each leg is computed once and reused by every visiting order
        if (a, b) not in legs:
            raw= astar(obs, stops[a], stops[b])
            if raw is None:
                legs[(a, b)]= (math.inf, None)
            else:
                pts= smooth(obs, raw)
                legs[(a, b)]= (sum(math.dist(p, q) for p, q in zip(pts, pts[1:])), pts)
        return legs[(a, b)]

    best, best_order= math.inf, None
    for order in itertools.permutations(range(1, len(coords)+1)):
        seq= (0,)+order+(len(stops)-1,)
        cost= sum(leg(a, b)[0] for a, b in zip(seq, seq[1:]))
        if cost < best:
            best, best_order= cost, seq
    if best_order is None:
        return None

    waypoints= [start]
    for a, b in zip(best_order, best_order[1:]):
        waypoints+= leg(a, b)[1][1:]
    return densify(waypoints)



def draw_result(img, obstacle_mask, start, goal, path):
    out = img.copy()
    contours, _ = cv2.findContours(obstacle_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(out, contours, -1, (0, 0, 255), 2)
    
    if len(path) >= 2:
        pts = np.array(path, dtype=np.int32).reshape((-1, 1, 2))
        cv2.polylines(out, [pts], False, (255, 0, 0), 3, cv2.LINE_AA)
    return out

coords= [t[:2] for t in casualty]

path= shortest_route(start, end, coords, safe)
if path is None:
    cv2.imshow("img",img)
    cv2.imshow("obstacles",obstacle)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    raise SystemExit("No collision-free path exists.")
result = draw_result(img, obstacle, start, end, path)

print("1. Mask")
print("2. Casualty info:")
print("Number of Casualties= ",len(casualty))
print("Casualty coords= ",coords)
print("3. Rover Path:")
print(path)

def path_score(c,priority):
    for p in range(len(path)):
        if c==path[p]:
            dis=len(path[:p])
            break
    disp= math.hypot(abs(c[0]-start[0]),abs(c[1]-start[1]))
    score= (disp/dis)*priority
    return score

print("4. Path Score")
k=1
total=0
for cas in casualty:
    pt= (cas[0],cas[1])
    total+= path_score(pt,cas[4])
    print("Casualty ",k,": Priority= ", cas[4],", Score= ", path_score(pt,cas[4]))
    k+=1
    
print("Total path Score= ", total)
print("\n5. Total Travel Time= ", int(len(path)/20))


cv2.imshow("Traversable vs Non Traversable",obstacle)
cv2.imshow("final path",result) #final path
cv2.waitKey(0)
cv2.destroyAllWindows()

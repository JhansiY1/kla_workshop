import json
import sys
import math
from shapely.geometry import Polygon, box
from queue import LifoQueue
import csv




def create_flat_top_hexagon(center_x: float, center_y: float, side_length: float) -> Polygon:

    vertices = []
    for i in range(6):
        # Angles at 0, 60, 120, 180, 240, and 300 degrees give horizontal top/bottom edges
        angle_rad = math.radians(60 * i)
        x = center_x + side_length * math.cos(angle_rad)
        y = center_y + side_length * math.sin(angle_rad)
        vertices.append((x, y))

    return Polygon(vertices)


def find_intersection(x,y,w,h,cx,cy,a):
    rect = box(x, y, x+w, y+h)
    hexagon = create_flat_top_hexagon(cx,cy,a)   
    # print(f"WKT: {hexagon.wkt}")
    # print(f"Area: {hexagon.area:.2f}")
    intersection = rect.intersection(hexagon)

    # # 4. Extract Results
    # if intersection.is_empty:
    #     print("The shapes do not intersect.")
    # else:
    #     print(f"Intersection Area: {intersection.area:.2f}")
    #     # Get the (x, y) coordinates of the resulting polygon
    #     coords = list(intersection.exterior.coords)
    #     print("Intersection Vertices:", coords)
    return round(intersection.area,6)


def rect_area(w,h):
    return w*h

def get_CareArea_covered(x,y,w,h,a):
    hexagonal_cx=(x+(a/2))
    hexagonal_cy=(y+(a/2))
    area_to_be_covered=rect_area(w,h)
    hex_centers=[]

    stack = LifoQueue()
    stack.put([hexagonal_cx,hexagonal_cy])


    while not stack.empty():
        [newcx,newcy]=stack.get()

        area_overlap=find_intersection(x,y,w,h,newcx,newcy,a)

        if area_overlap==0:
            continue
        else:
            hex_centers.append([newcx,newcy])
            stack.put([newcx+((3*a)/2),(newcy+(math.sqrt(3)*a)/2)])
            stack.put([newcx,(newcy+(math.sqrt(3)*a))])
            stack.put([newcx+((3*a)/2),newcy-((math.sqrt(3)*a)/2)])
    return hex_centers



def main() -> int:
    Header=["hcx","hcy"]
    result=[]
    with open("Milestone1_input.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for d in data:
        res=[]
        
        rectangles=d['care_areas']

        for r in rectangles:
            hex_centers=[]
            hex_centers=get_CareArea_covered(r[0],r[1],r[2],r[3],data[0]['side'])
            res.extend(hex_centers)
            # print(f"for rectangle {r}")
            # print(f"hexagons needed {len(hex_centers)}")

        result.append(res)
        print(len(res))

    with open("output.json", "w") as f:
        json.dump(result, f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
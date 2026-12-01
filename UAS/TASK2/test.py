import cv2
import numpy as np

def identify_shape(approx):
    """Returns the name of the polygon based on the number of vertices."""
    vertices = len(approx)
    if vertices == 3:
        return "Triangle"
    elif vertices == 4:
        return "Square"
    elif vertices == 5:
        return "Pentagon"
    elif vertices == 6:
        return "Hexagon"
    return "Unknown"

def is_duplicate_border(candidate, existing):
    """
    Returns True if 'candidate' is just the inner edge of 'existing's thick black border.
    """
    # Check if candidate's center is inside the existing polygon
    inside = cv2.pointPolygonTest(existing['contour'], candidate['center'], False) >= 0
    if not inside:
        return False

    area_ratio = candidate['area'] / existing['area']
    dist = np.hypot(candidate['center'][0] - existing['center'][0],
                    candidate['center'][1] - existing['center'][1])

    # 1. Any nested contour taking up > 40% of the parent's area is a border duplicate
    if area_ratio > 0.40:
        return True

    # 2. Concentric contour with the same shape name or > 20% area is a border duplicate
    if dist < 35 and (candidate['name'] == existing['name'] or area_ratio > 0.20):
        return True

    return False

def main():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        blurred = cv2.GaussianBlur(gray, (5, 5), 0)
        edges = cv2.Canny(blurred, 50, 150)

        # Use MORPH_CLOSE instead of dilate so borders don't get artificially thickened
        kernel = np.ones((3, 3), np.uint8)
        edges = cv2.morphologyEx(edges, cv2.MORPH_CLOSE, kernel)

        contours, _ = cv2.findContours(edges, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

        candidates = []
        frame_area = frame.shape[0] * frame.shape[1]

        # 1. Collect all valid polygon candidates
        for contour in contours:
            area = cv2.contourArea(contour)
            if 800 < area < 0.85 * frame_area:
                perimeter = cv2.arcLength(contour, True)
                approx = cv2.approxPolyDP(contour, 0.03 * perimeter, True)

                if not cv2.isContourConvex(approx):
                    continue

                shape_name = identify_shape(approx)
                if shape_name != "Unknown":
                    M = cv2.moments(approx)
                    if M["m00"] != 0:
                        cX = int(M["m10"] / M["m00"])
                        cY = int(M["m01"] / M["m00"])
                        candidates.append({
                            'name': shape_name,
                            'contour': approx,
                            'area': area,
                            'center': (cX, cY)
                        })

        # 2. Sort largest to smallest and filter out duplicate inner-border contours
        candidates.sort(key=lambda x: x['area'], reverse=True)
        unique_shapes = []

        for cand in candidates:
            if not any(is_duplicate_border(cand, kept) for kept in unique_shapes):
                unique_shapes.append(cand)

        # 3. Determine containment among unique shapes
        for i, child in enumerate(unique_shapes):
            # Look for the smallest enclosing parent polygon
            parent = None
            for j in range(i - 1, -1, -1):
                potential_parent = unique_shapes[j]
                if cv2.pointPolygonTest(potential_parent['contour'], child['center'], False) >= 0:
                    parent = potential_parent
                    break

            if parent is not None:
                label_text = f"{child['name']} in a {parent['name']}"
                cX, cY = child['center']

                # Draw outer parent in Blue, inner child in Green
                cv2.drawContours(frame, [parent['contour']], -1, (255, 0, 0), 3)
                cv2.drawContours(frame, [child['contour']], -1, (0, 255, 0), 3)

                # Draw readable label box
                (tw, th), _ = cv2.getTextSize(label_text, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
                tx = cX - tw // 2
                ty = cY
                cv2.rectangle(frame, (tx - 5, ty - th - 5), (tx + tw + 5, ty + 5), (0, 0, 0), -1)
                cv2.putText(frame, label_text, (tx, ty),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        cv2.imshow("Polygon Containment Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
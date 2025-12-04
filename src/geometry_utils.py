from shapely import wkt
from shapely.geometry import LineString, Point
from shapely.ops import substring

def load_geometry(wkt_str):
    if not wkt_str:
        return None
    try:
        return wkt.loads(wkt_str.read() if hasattr(wkt_str, 'read') else wkt_str)
    except Exception as e:
        print(f"Error loading WKT: {e}")
        return None

def get_line_endpoints(line_geom):
    """Returns (start_point, end_point) of a LineString."""
    if isinstance(line_geom, LineString):
        coords = list(line_geom.coords)
        return Point(coords[0]), Point(coords[-1])
    return None, None

def is_line_reversed(line_geom, point_geom):
    """
    Determines if the line is drawn in the wrong direction relative to the point.
    
    Rule:
    - The Point indicates the OUTPUT (Exit) of the line.
    - The Line should be drawn from INPUT to OUTPUT.
    - So, the Point should be closer to the END of the line.
    
    Returns:
        True if the line is REVERSED (Point is closer to Start).
        False if the line is CORRECT (Point is closer to End).
    """
    start, end = get_line_endpoints(line_geom)
    if not start or not end:
        return False
    
    dist_to_start = point_geom.distance(start)
    dist_to_end = point_geom.distance(end)
    
    # If point is closer to Start than End, it means Start is the Output.
    # But we want End to be the Output.
    # So if Point is near Start, the line was drawn Output -> Input (Wrong).
    return dist_to_start < dist_to_end

def reverse_line_wkt(line_geom):
    """Reverses the direction of a LineString and returns WKT."""
    if isinstance(line_geom, LineString):
        reversed_line = LineString(list(line_geom.coords)[::-1])
        return reversed_line.wkt
    return None

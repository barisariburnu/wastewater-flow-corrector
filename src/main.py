import os
import sys
from dotenv import load_dotenv
from shapely.strtree import STRtree
from db import get_connection, get_sdo_geometry_as_wkt
from geometry_utils import load_geometry, is_line_reversed, reverse_line_wkt

# Load environment variables
load_dotenv()

BUFFER_SIZE = float(os.getenv("BUFFER_SIZE", 2.0))
SOURCE_TABLE = os.getenv("SOURCE_TABLE", "ATIKSU.ATIKSU")
TARGET_TABLE = os.getenv("TARGET_TABLE", "ATIKSU.ATIKSU_REV")
SYMBOL_TABLE = os.getenv("SYMBOL_TABLE", "ATIKSU.SEMBOL")

def main():
    conn = get_connection()
    if not conn:
        return

    try:
        print("Fetching Data...")
        cursor = conn.cursor()
        
        # Fetch Lines
        # Assuming ID is the unique identifier
        lines_data = get_sdo_geometry_as_wkt(cursor, SOURCE_TABLE, "GEOMETRY", "ID")
        print(f"Fetched {len(lines_data)} lines.")
        
        # Fetch Points
        points_data = get_sdo_geometry_as_wkt(cursor, SYMBOL_TABLE, "GEOMETRY", "ID1") # ID1 based on DDL
        print(f"Fetched {len(points_data)} points.")

        # Parse Geometries
        lines = []
        for row in lines_data:
            geom = load_geometry(row[1])
            if geom:
                lines.append({'id': row[0], 'geom': geom})
        
        points = []
        for row in points_data:
            geom = load_geometry(row[1])
            if geom:
                points.append({'id': row[0], 'geom': geom})

        if not lines or not points:
            print("No geometry data found.")
            return

        # Build Spatial Index for Points
        print("Building Spatial Index...")
        point_geoms = [p['geom'] for p in points]
        tree = STRtree(point_geoms)

        candidates = []

        print(f"Finding matches within buffer {BUFFER_SIZE}...")
        for line in lines:
            line_geom = line['geom']
            # Query points within buffer of the line
            # STRtree.query(geom) returns indices of geometries in the tree that intersect the envelope of geom
            # We need to check actual distance
            
            # Efficient query: buffer the line and query
            # Or just query and check distance
            # query() returns indices
            possible_indices = tree.query(line_geom.buffer(BUFFER_SIZE))
            
            for idx in possible_indices:
                point = points[idx]
                dist = line_geom.distance(point['geom'])
                
                if dist <= BUFFER_SIZE:
                    candidates.append({
                        'line': line,
                        'point': point,
                        'dist': dist
                    })

        # Sort candidates by distance (Greedy approach)
        candidates.sort(key=lambda x: x['dist'])

        used_lines = set()
        used_points = set()
        reversed_lines = []

        print("Processing matches...")
        for cand in candidates:
            line_id = cand['line']['id']
            point_id = cand['point']['id']

            if line_id in used_lines or point_id in used_points:
                continue

            # Match found
            used_lines.add(line_id)
            used_points.add(point_id)

            # Check Direction
            if is_line_reversed(cand['line']['geom'], cand['point']['geom']):
                # Reverse Line
                reversed_wkt = reverse_line_wkt(cand['line']['geom'])
                reversed_lines.append({
                    'id': line_id,
                    'wkt': reversed_wkt
                })

        print(f"Found {len(reversed_lines)} lines to reverse.")

        # Insert into ATIKSU_BORU_REV
        if reversed_lines:
            print(f"Inserting into {TARGET_TABLE}...")
            # We need to copy all attributes from original table and update geometry
            # Efficient way: INSERT INTO ... SELECT ... FROM ATIKSU_BORU WHERE ID = :id
            # But we need to update the geometry.
            # So:
            # 1. Select row from ATIKSU_BORU
            # 2. Update Geometry
            # 3. Insert into REV
            
            # Alternatively, using PL/SQL or Python loop.
            # Since we have the ID and the new WKT, we can do:
            # INSERT INTO ATIKSU_BORU_REV SELECT * FROM ATIKSU_BORU WHERE ID = :id
            # UPDATE ATIKSU_BORU_REV SET GEOMETRY = SDO_GEOMETRY(:wkt) WHERE ID = :id
            
            # Or better: construct the INSERT statement with the new geometry.
            # But constructing SDO_GEOMETRY from WKT in SQL is easy: SDO_UTIL.FROM_WKTGEOMETRY(:wkt)
            
            for item in reversed_lines:
                # 1. Copy record
                copy_sql = f"INSERT INTO {TARGET_TABLE} SELECT * FROM {SOURCE_TABLE} WHERE ID = :id"
                cursor.execute(copy_sql, {'id': item['id']})
                
                # 2. Update Geometry
                update_sql = f"""
                    UPDATE {TARGET_TABLE} 
                    SET GEOMETRY = SDO_UTIL.FROM_WKTGEOMETRY(:wkt) 
                    WHERE ID = :id
                """
                cursor.execute(update_sql, {'wkt': item['wkt'], 'id': item['id']})
            
            conn.commit()
            print("Insertion complete.")
        else:
            print("No lines needed reversing.")

    except Exception as e:
        print(f"An error occurred: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    main()

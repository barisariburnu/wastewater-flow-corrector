import os
import oracledb
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    """
    Establishes a connection to the Oracle database using credentials from .env.
    """
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    dsn = os.getenv("DB_DSN")

    if not all([user, password, dsn]):
        raise ValueError("Missing database credentials in .env file.")

    try:
        # Initialize Oracle Client for Thick Mode if needed
        # This is required for older DB versions (DPY-3010)
        lib_dir = os.getenv("ORACLE_CLIENT_LIB_DIR")
        if lib_dir:
            try:
                oracledb.init_oracle_client(lib_dir=lib_dir)
            except oracledb.DatabaseError as e:
                # Client might already be initialized
                pass
        else:
             # Try initializing without arguments (uses PATH)
            try:
                oracledb.init_oracle_client()
            except oracledb.DatabaseError:
                pass

        connection = oracledb.connect(
            user=user,
            password=password,
            dsn=dsn
        )
        return connection
    except oracledb.Error as e:
        print(f"Error connecting to Oracle DB: {e}")
        raise

def get_sdo_geometry_as_wkt(cursor, table_name, geometry_column, id_column, where_clause="1=1"):
    """
    Fetches ID and Geometry (as WKT) from a table.
    Note: SDO_UTIL.TO_WKTGEOMETRY is used to convert SDO_GEOMETRY to WKT.
    """
    sql = f"""
        SELECT {id_column}, SDO_UTIL.TO_WKTGEOMETRY({geometry_column}) as wkt 
        FROM {table_name} 
        WHERE {where_clause}
    """
    cursor.execute(sql)
    return cursor.fetchall()

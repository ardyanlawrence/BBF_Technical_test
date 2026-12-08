import json
import sqlite3
from pathlib import Path

APPENDIX_A_JSON = """
[
   {
      "type":"folder",
      "name":"Episode123",
      "children":[
         {
            "type":"folder",
            "name":"Shot045",
            "children":[
               {
                  "type":"folder",
                  "name":"Scenes",
                  "children":[
                     {
                        "type":"file",
                        "name":"Episode123_Shot045_V001.mov"
                     },
                     {
                        "type":"file",
                        "name":"Episode123_Shot045_V002.mov"
                     },
                     {
                        "type":"file",
                        "name":"Episode123_Shot045_V003.mov"
                     }
                  ]
               },
               {
                  "type":"file",
                  "name":"Readme.md"
               }
            ]
         }
      ]
   },
   {
      "type":"folder",
      "name":"Episode678",
      "children":[
         {
            "type":"folder",
            "name":"Shot009",
            "children":[
               {
                  "type":"folder",
                  "name":"Scenes",
                  "children":[
                     {
                        "type":"file",
                        "name":"Episode678_Shot009_V001.mov"
                     }
                  ]
               },
               {
                  "type":"file",
                  "name":"Readme.md"
               }
            ]
         }
      ]
   },
   {
      "type":"folder",
      "name":"Episode456",
      "children":[
         {
            "type":"folder",
            "name":"Shot101",
            "children":[
               {
                  "type":"folder",
                  "name":"Scenes",
                  "children":[
                     {
                        "type":"file",
                        "name":"Episode456_Shot101_V001.mov"
                     }
                  ]
               },
               {
                  "type":"file",
                  "name":"Readme.md"
               }
            ]
         }
      ]
   }
]
"""


def init_db(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS file_system_nodes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            parent_id INTEGER NULL,
            name TEXT NOT NULL,
            node_type TEXT NOT NULL CHECK(node_type IN ('folder', 'file')),
            full_path TEXT NOT NULL UNIQUE,
            FOREIGN KEY (parent_id) REFERENCES file_system_nodes(id) ON DELETE CASCADE
        );
        """
    )
    conn.commit()
    return conn


def insert_nodes(cursor: sqlite3.Cursor, nodes: list[dict], parent_id: int | None = None, parent_path: str = "",) -> None:
    for item in nodes:
        name = item["name"]
        node_type = item["type"]
        full_path = f"{parent_path}/{name}" if parent_path else name

        cursor.execute(
            """
            INSERT INTO file_system_nodes (parent_id, name, node_type, full_path)
            VALUES (?, ?, ?, ?)
            """,
            (parent_id, name, node_type, full_path),
        )
        current_id = cursor.lastrowid

        if node_type == "folder" and "children" in item:
            insert_nodes(cursor, item["children"], current_id, full_path)


def main() -> None:
    db_file = "production_assets.db"
    Path(db_file).unlink(missing_ok=True)

    data = json.loads(APPENDIX_A_JSON)
    conn = init_db(db_file)

    try:
        with conn:
            cursor = conn.cursor()
            insert_nodes(cursor, data)

        print(f"Database '{db_file}' created successfully:\n")
        for row in conn.execute("SELECT id, parent_id, node_type, full_path FROM file_system_nodes"):
            print(f"ID: {row[0]:<2} | Parent: {str(row[1]):<4} | Type: {row[2]:<6} | Path: {row[3]}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
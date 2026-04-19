import sqlite3
import json
import os

class WorldDB:
    def __init__(self, db_path="data/auren_world.db"):
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self):
        """Tier 0: Crea el esquema relacional de Auren."""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Tabla de Nodos (Grafo del Mundo)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS nodes (
                id INTEGER PRIMARY KEY,
                name TEXT,
                x REAL,
                y REAL,
                connections TEXT, -- JSON list of IDs
                dist_to_capital INTEGER,
                bread_capacity INTEGER DEFAULT 300,
                bread_current INTEGER DEFAULT 50,
                growth_rate REAL DEFAULT 0.02
            )
        """)

        # Tabla de Agentes (Persistencia de Identidad y Alma)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS agents (
                id INTEGER PRIMARY KEY,
                name TEXT,
                identity TEXT,
                personality_greedy REAL,
                personality_survival REAL,
                personality_social REAL,
                elo REAL DEFAULT 800,
                position INTEGER,
                state TEXT DEFAULT 'VIVO',
                FOREIGN KEY(position) REFERENCES nodes(id)
            )
        """)

        # Tabla de Crónicas (Eventos Históricos)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chronicles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tick INTEGER,
                agent_id INTEGER,
                event_type TEXT,
                description TEXT,
                FOREIGN KEY(agent_id) REFERENCES agents(id)
            )
        """)

        conn.commit()
        conn.close()

    def save_world(self, nodes, agents_data=None):
        """Guarda el estado completo del mundo."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Guardar Nodos
        for n_id, node in nodes.items():
            cursor.execute("""
                INSERT OR REPLACE INTO nodes 
                (id, name, x, y, connections, dist_to_capital, bread_capacity, bread_current, growth_rate)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                n_id, node["name"], node["x"], node["y"], 
                json.dumps(node["connections"]), node["dist_to_capital"],
                node["capacity"], node["resources"]["bread"], node["growth_rate"]
            ))

        # Guardar Agentes (Si se proporcionan)
        if agents_data:
            for a_id, agent in agents_data.items():
                cursor.execute("""
                    INSERT OR REPLACE INTO agents 
                    (id, name, identity, personality_greedy, personality_survival, personality_social, elo, position, state)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    a_id, agent["name"], agent["soul"]["identity"],
                    agent["personality"]["greedy"], agent["personality"]["survival"], agent["personality"]["social"],
                    agent["elo"], agent["position"], agent["state"]
                ))

        conn.commit()
        conn.close()

    def load_nodes(self):
        """Carga el grafo desde la DB."""
        if not os.path.exists(self.db_path): return None
        
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM nodes")
        rows = cursor.fetchall()
        
        nodes = {}
        for row in rows:
            nodes[row["id"]] = {
                "id": row["id"],
                "name": row["name"],
                "x": row["x"],
                "y": row["y"],
                "connections": json.loads(row["connections"]),
                "dist_to_capital": row["dist_to_capital"],
                "capacity": row["bread_capacity"],
                "growth_rate": row["growth_rate"],
                "resources": {"bread": row["bread_current"]}
            }
        
        conn.close()
        return nodes

import requests
import json
import time

class OllamaBridge:
    def __init__(self, model="gemma2:2b", base_url="http://localhost:11434"):
        self.model = model
        self.base_url = base_url
        self.generate_url = f"{base_url}/api/generate"

    def generate_decision(self, prompt):
        """
        Envía un prompt a Ollama y espera una respuesta estructurada.
        """
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0.7,
                "num_predict": 128
            }
        }

        try:
            response = requests.post(self.generate_url, json=payload, timeout=10)
            if response.status_code == 200:
                data = response.json()
                return data.get("response", "{}")
            else:
                return f'{{"error": "Status {response.status_code}"}}'
        except Exception as e:
            return f'{{"error": "{str(e)}"}}'

    def get_structured_prompt(self, agent_data, node_data, neighbors_data):
        """
        Crea un prompt optimizado para que el LLM actúe como el 'Alma' del agente.
        """
        prompt = f"""
        ERES EL ALMA DE UN AGENTE EN EL REINO DE AUREN.
        IDENTIDAD: {agent_data.get('name', 'Agente')}
        ESTADO ACTUAL:
        - Hambre: {agent_data.get('hunger', 100):.1f}%
        - Pan en inventario: {agent_data.get('inventory', {}).get('bread', 0)}
        - Ubicación: {node_data.get('name')}
        
        ENTORNO (Nodos conectados):
        {json.dumps(neighbors_data, indent=2)}
        
        TU OBJETIVO ES SOBREVIVIR. La Capital (Nodo 0) suele tener más pan pero más gente.
        
        RESPONDE ÚNICAMENTE CON UN JSON SIGUIENDO ESTE FORMATO:
        {{
            "pensamiento": "Breve explicación de por qué tomas esta decisión",
            "accion": "MOVE" o "FORAGE" o "IDLE",
            "target_node": ID_DEL_NODO_SI_ES_MOVE (o null)
        }}
        """
        return prompt

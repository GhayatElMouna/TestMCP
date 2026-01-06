from mcp.server.fastmcp import FastMCP
import os
import json

# Chemin absolu vers le dossier resources
FLIGHTS_PATH = os.path.join(os.path.dirname(__file__), "flights.json")

# Création du serveur
mcp = FastMCP(name="Aéroport Info")

# Fonction helper pour charger les vols depuis le fichier JSON
def _load_flights():
    with open(FLIGHTS_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("flights", [])

@mcp.tool()
def get_flight_by_number(flight_number: str) -> str:
    """Retourne le détail d'un vol donné par son numéro."""
    flights = _load_flights()
    for f in flights:
        if f.get("flight_number") == flight_number.upper():
            return json.dumps(f, ensure_ascii=False, indent=2)
    return f"Vol {flight_number.upper()} non trouvé."

@mcp.tool()
def get_flights_by_destination(destination: str) -> str:
    """Liste tous les vols vers une destination donnée (code IATA ou nom)."""
    flights = _load_flights()
    filtered = [f for f in flights if destination.upper() in f.get("arrival_city", "").upper()]
    if not filtered:
        return f"Aucun vol trouvé pour {destination.upper()}."
    return json.dumps(filtered, ensure_ascii=False, indent=2)

@mcp.tool()
def get_flights_by_status(status: str) -> str:
    """Liste les vols ayant un statut particulier (retardé, disponible, réservé, etc.)."""
    flights = _load_flights()
    filtered = [f for f in flights if f.get("status", "").lower() == status.lower()]
    if not filtered:
        return f"Aucun vol avec le statut '{status}'."
    return json.dumps(filtered, ensure_ascii=False, indent=2)

@mcp.resource("flights://today")
def flights_resource():
    """Resource qui expose la liste des vols du jour."""
    with open(FLIGHTS_PATH, "r", encoding="utf-8") as f:
        return f.read()

if __name__ == "__main__":
    mcp.run(transport="stdio")

from mcp.server.fastmcp import FastMCP

# Create an instance of FastMCP
# All parameters are optional
mcp = FastMCP(
    name="MyCalculator"
)
@mcp.tool()#pour dire que c'est un outil qu'on peut utiliser
def say_hello(name:str) -> str:
    """Retourne un message de bienvenue"""
    return f'Hello {name}!'

if __name__ == "__main__":
    mcp.run(transport="stdio")#.run mode de transpot local stdio , mode de transport externe http sse
#on peut le laisser vide ou preciser qu on va se connecter en local 
#c'est un serveur local qu'on a crée 

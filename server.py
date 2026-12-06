from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

# Отключаем проверку Host-заголовка (DNS-rebinding protection), чтобы MCP
# принимал подключения по IP/домену из локальной сети, а не только по 127.0.0.1.
mcp = FastMCP(
    "greenfish_webtools",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=False
    ),
)
"""
Airflow API v1 (2.x) MCP tools.
Imports common tools and sets v1-specific request function.
"""

from ..functions import airflow_request as airflow_request_v1
from . import common_tools
import logging

logger = logging.getLogger(__name__)

def register_tools(mcp, *, allow_modify: bool = False) -> None:
    """Register shared tools for v1, opting into state changes when enabled."""
    
    logger.info("Initializing MCP server for Airflow API v1")
    logger.info("Loading Airflow API v1 tools (Airflow 2.x)")
    
    # Set the global request function to v1
    common_tools.airflow_request = airflow_request_v1
    
    common_tools.register_common_tools(mcp, allow_modify=allow_modify)

import json
import httpx
from typing import Dict, Any, Optional, List
from app.config import settings

class TrellusAPIClient:
    def __init__(self):
        self.base_url = settings.TRELLUS_BASE_URL
        self.timeout = settings.REQUEST_TIMEOUT
    
    def _prepare_headers(self, params: Dict[str, Any]) -> Dict[str, str]:
        """Convert parameters to JSON-stringified headers as required by Trellus API"""
        headers = {
            "Content-Type": "text/plain"
        }
        
        for key, value in params.items():
            if value is not None:
                headers[key] = json.dumps(value)
        
        return headers
    
    async def _make_request(self, endpoint: str, params: Dict[str, Any]) -> Dict[str, Any]:
        """Make GET request to Trellus API with JSON-stringified headers"""
        headers = self._prepare_headers(params)
        url = f"{self.base_url}/{endpoint}"
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
    
    async def get_visible_accounts(self, api_key: str, team_id: Optional[str] = None) -> Dict[str, Any]:
        """Get list of all users/team members who can make calls"""
        params = {
            "api_key": api_key
        }
        
        if team_id:
            params["team_id"] = team_id
        
        return await self._make_request("get-visible-accounts", params)
    
    async def get_metric_details_v6(
        self,
        api_key: str,
        start: int,
        end: int,
        aggregate: str,
        column_name: str,
        table: str,
        group_by_columns: Optional[List[str]] = None,
        filters: Optional[List[List[Dict[str, Any]]]] = None,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get call/session metrics with filtering and aggregation"""
        params = {
            "api_key": api_key,
            "start": start,
            "end": end,
            "aggregate": aggregate,
            "column_name": column_name,
            "table": table
        }
        
        if group_by_columns:
            params["group_by_columns"] = group_by_columns
        
        if filters:
            params["filters"] = filters
        
        if team_id:
            params["team_id"] = team_id
        
        return await self._make_request("metric-details-v6", params)
    
    async def get_custom_definitions(self, api_key: str, team_id: Optional[str] = None) -> Dict[str, Any]:
        """Get custom definitions (placeholder - not fully documented in API docs)"""
        params = {
            "api_key": api_key
        }
        
        if team_id:
            params["team_id"] = team_id
        
        return await self._make_request("custom-definitions", params)

# Singleton instance
trellus_client = TrellusAPIClient()

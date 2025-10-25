from typing import Dict, Any, Optional
from fastapi import HTTPException
from app.services.trellus_client import trellus_client

class AccountsController:
    
    async def get_visible_accounts(self, api_key: str, team_id: Optional[str] = None) -> Dict[str, Any]:
        """Get list of all users/team members who can make calls"""
        try:
            result = await trellus_client.get_visible_accounts(api_key, team_id)
            return result
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error fetching visible accounts: {str(e)}")

# Singleton instance
accounts_controller = AccountsController()

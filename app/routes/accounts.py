from fastapi import APIRouter, Query, Header
from typing import Dict, Any, Optional
from app.controllers.accounts_controller import accounts_controller

router = APIRouter()

@router.get("/accounts/visible")
async def get_visible_accounts(
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> Dict[str, Any]:
    """
    Get list of all users/team members who can make calls.
    
    - **api_key**: Your Trellus API authentication key (passed as header)
    - **team_id**: Optional team ID to filter results
    """
    return await accounts_controller.get_visible_accounts(api_key, team_id)

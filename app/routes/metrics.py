from fastapi import APIRouter, Query, Header
from typing import Dict, Any, Optional, List
from app.controllers.metrics_controller import metrics_controller

router = APIRouter()

@router.get("/metrics/details")
async def get_metric_details_v6(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    aggregate: str = Query(..., description="Aggregation type: COUNT or SUM"),
    column_name: str = Query(..., description="Column to aggregate"),
    table: str = Query(..., description="Database table name"),
    api_key: str = Header(..., description="Trellus API key"),
    group_by_columns: Optional[str] = Query(None, description="Comma-separated columns to group by"),
    filters: Optional[str] = Query(None, description="JSON string of filter conditions"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get call/session metrics with filtering and aggregation.
    
    - **start**: Start timestamp in microseconds
    - **end**: End timestamp in microseconds  
    - **aggregate**: Aggregation type (COUNT or SUM)
    - **column_name**: Column to aggregate
    - **table**: Database table (SESSIONS_V2, SESSION_METRICS, CALL_METRICS, PROSPECT_INFO)
    - **api_key**: Your Trellus API authentication key (passed as header)
    - **group_by_columns**: Comma-separated columns to group by (e.g., "resource_id")
    - **filters**: JSON string of filter conditions
    - **team_id**: Optional team ID to filter results
    """
    # Parse group_by_columns if provided
    group_by_list = None
    if group_by_columns:
        group_by_list = [col.strip() for col in group_by_columns.split(",")]
    
    # Parse filters if provided
    filters_list = None
    if filters:
        import json
        filters_list = json.loads(filters)
    
    return await metrics_controller.get_metric_details_v6(
        api_key=api_key,
        start=start,
        end=end,
        aggregate=aggregate,
        column_name=column_name,
        table=table,
        group_by_columns=group_by_list,
        filters=filters_list,
        team_id=team_id
    )

@router.get("/metrics/total-dials")
async def get_total_dials(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get total dials (all calls) for each user.
    
    Returns array of [user_id, count] pairs.
    """
    return await metrics_controller.get_total_dials(api_key, start, end, team_id)

@router.get("/metrics/connected-calls")
async def get_connected_calls(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get connected calls (live_duration > 0) for each user.
    
    Returns array of [user_id, count] pairs.
    """
    return await metrics_controller.get_connected_calls(api_key, start, end, team_id)

@router.get("/metrics/outbound-calls")
async def get_outbound_calls(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get outbound calls only (is_inbound = false) for each user.
    
    Returns array of [user_id, count] pairs.
    """
    return await metrics_controller.get_outbound_calls(api_key, start, end, team_id)

@router.get("/metrics/pitch-calls")
async def get_pitch_calls(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get pitch calls (stage in PITCHED/CONVERSATION/BOOKED AND duration > 60 seconds).
    
    Returns array of [user_id, count] pairs.
    """
    return await metrics_controller.get_pitch_calls(api_key, start, end, team_id)

@router.get("/metrics/conversation-calls")
async def get_conversation_calls(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get conversation calls (stage in CONVERSATION/BOOKED AND duration > 90 seconds).
    
    Returns array of [user_id, count] pairs.
    """
    return await metrics_controller.get_conversation_calls(api_key, start, end, team_id)

@router.get("/metrics/booked-meetings")
async def get_booked_meetings(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get booked meetings (stage = BOOKED).
    
    Returns array of [user_id, count] pairs.
    """
    return await metrics_controller.get_booked_meetings(api_key, start, end, team_id)

@router.get("/metrics/total-call-duration")
async def get_total_call_duration(
    start: int = Query(..., description="Start timestamp in microseconds"),
    end: int = Query(..., description="End timestamp in microseconds"),
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> List[List[Any]]:
    """
    Get total call duration for each user.
    
    Returns array of [user_id, total_duration_seconds] pairs.
    """
    return await metrics_controller.get_total_call_duration(api_key, start, end, team_id)

@router.get("/metrics/custom-definitions")
async def get_custom_definitions(
    api_key: str = Header(..., description="Trellus API key"),
    team_id: Optional[str] = Query(None, description="Specific team ID (optional)")
) -> Dict[str, Any]:
    """
    Get custom definitions.
    
    - **api_key**: Your Trellus API authentication key (passed as header)
    - **team_id**: Optional team ID to filter results
    """
    return await metrics_controller.get_custom_definitions(api_key, team_id)

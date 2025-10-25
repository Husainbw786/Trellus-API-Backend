from typing import Dict, Any, Optional, List
from fastapi import HTTPException
from app.services.trellus_client import trellus_client

class MetricsController:
    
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
        try:
            result = await trellus_client.get_metric_details_v6(
                api_key=api_key,
                start=start,
                end=end,
                aggregate=aggregate,
                column_name=column_name,
                table=table,
                group_by_columns=group_by_columns,
                filters=filters,
                team_id=team_id
            )
            return result
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error fetching metric details: {str(e)}")
    
    async def get_total_dials(
        self,
        api_key: str,
        start: int,
        end: int,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get total dials (all calls) for each user"""
        return await self.get_metric_details_v6(
            api_key=api_key,
            start=start,
            end=end,
            aggregate="COUNT",
            column_name="session_id",
            table="SESSIONS_V2",
            group_by_columns=["resource_id"],
            filters=[],
            team_id=team_id
        )
    
    async def get_connected_calls(
        self,
        api_key: str,
        start: int,
        end: int,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get connected calls (live_duration > 0) for each user"""
        filters = [[{
            "column_name": "live_duration",
            "table": "SESSION_METRICS",
            "operator": "GT",
            "value_safe": 0
        }]]
        
        return await self.get_metric_details_v6(
            api_key=api_key,
            start=start,
            end=end,
            aggregate="COUNT",
            column_name="session_id",
            table="SESSIONS_V2",
            group_by_columns=["resource_id"],
            filters=filters,
            team_id=team_id
        )
    
    async def get_outbound_calls(
        self,
        api_key: str,
        start: int,
        end: int,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get outbound calls only (is_inbound = false) for each user"""
        filters = [[{
            "column_name": "is_inbound",
            "table": "CALL_METRICS",
            "operator": "EQ",
            "value_safe": False
        }]]
        
        return await self.get_metric_details_v6(
            api_key=api_key,
            start=start,
            end=end,
            aggregate="COUNT",
            column_name="session_id",
            table="SESSIONS_V2",
            group_by_columns=["resource_id"],
            filters=filters,
            team_id=team_id
        )
    
    async def get_pitch_calls(
        self,
        api_key: str,
        start: int,
        end: int,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get pitch calls (stage in PITCHED/CONVERSATION/BOOKED AND duration > 60 seconds)"""
        filters = [[
            {
                "column_name": "stage",
                "table": "SESSION_METRICS",
                "operator": "IN",
                "value_safe": ["PITCHED", "CONVERSATION", "BOOKED"]
            },
            {
                "column_name": "live_duration",
                "table": "SESSION_METRICS",
                "operator": "GT",
                "value_safe": 60
            }
        ]]
        
        return await self.get_metric_details_v6(
            api_key=api_key,
            start=start,
            end=end,
            aggregate="COUNT",
            column_name="session_id",
            table="SESSIONS_V2",
            group_by_columns=["resource_id"],
            filters=filters,
            team_id=team_id
        )
    
    async def get_conversation_calls(
        self,
        api_key: str,
        start: int,
        end: int,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get conversation calls (stage in CONVERSATION/BOOKED AND duration > 90 seconds)"""
        filters = [[
            {
                "column_name": "stage",
                "table": "SESSION_METRICS",
                "operator": "IN",
                "value_safe": ["CONVERSATION", "BOOKED"]
            },
            {
                "column_name": "live_duration",
                "table": "SESSION_METRICS",
                "operator": "GT",
                "value_safe": 90
            }
        ]]
        
        return await self.get_metric_details_v6(
            api_key=api_key,
            start=start,
            end=end,
            aggregate="COUNT",
            column_name="session_id",
            table="SESSIONS_V2",
            group_by_columns=["resource_id"],
            filters=filters,
            team_id=team_id
        )
    
    async def get_booked_meetings(
        self,
        api_key: str,
        start: int,
        end: int,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get booked meetings (stage = BOOKED)"""
        filters = [[{
            "column_name": "stage",
            "table": "SESSION_METRICS",
            "operator": "IN",
            "value_safe": ["BOOKED"]
        }]]
        
        return await self.get_metric_details_v6(
            api_key=api_key,
            start=start,
            end=end,
            aggregate="COUNT",
            column_name="session_id",
            table="SESSIONS_V2",
            group_by_columns=["resource_id"],
            filters=filters,
            team_id=team_id
        )
    
    async def get_total_call_duration(
        self,
        api_key: str,
        start: int,
        end: int,
        team_id: Optional[str] = None
    ) -> List[List[Any]]:
        """Get total call duration for each user"""
        return await self.get_metric_details_v6(
            api_key=api_key,
            start=start,
            end=end,
            aggregate="SUM",
            column_name="live_duration",
            table="SESSION_METRICS",
            group_by_columns=["resource_id"],
            filters=[],
            team_id=team_id
        )
    
    async def get_custom_definitions(self, api_key: str, team_id: Optional[str] = None) -> Dict[str, Any]:
        """Get custom definitions"""
        try:
            result = await trellus_client.get_custom_definitions(api_key, team_id)
            return result
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Error fetching custom definitions: {str(e)}")

# Singleton instance
metrics_controller = MetricsController()

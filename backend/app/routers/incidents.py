"""
Safety incidents API router.
Provides endpoints for reporting unsafe zones and analyzing safety risks.
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import crud, schemas
from ..database import get_db
from ..services.safety_risk import safety_risk_service
from ..services.notification import notification_service

router = APIRouter(
    prefix="/incidents",
    tags=["incidents"]
)


@router.get("/", response_model=List[schemas.SafetyIncidentResponse])
async def get_safety_incidents(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=500, description="Maximum number of records to return"),
    severity: Optional[str] = Query(None, description="Filter by severity (Low, Medium, High, Critical)"),
    incident_type: Optional[str] = Query(None, description="Filter by incident type"),
    db: Session = Depends(get_db)
):
    """
    Get a list of safety incidents with optional filtering.
    
    **Query Parameters:**
    - skip: Pagination offset (default: 0)
    - limit: Maximum results (default: 100, max: 500)
    - severity: Filter by severity level (optional)
    - incident_type: Filter by incident type (optional)
    
    **Returns:**
    List of safety incidents ordered by most recent first.
    
    **Example Response:**
    ```json
    [
        {
            "id": 1,
            "location_name": "5th Ave & Main St",
            "latitude": 40.7128,
            "longitude": -74.0060,
            "incident_type": "Suspicious Activity",
            "severity": "High",
            "risk_score": 75.0,
            "timestamp": "2025-01-15T10:30:00Z",
            "report_count": 3,
            "is_active": true,
            "description": "Group loitering late at night"
        }
    ]
    ```
    """
    incidents = crud.get_safety_incidents(db, skip=skip, limit=limit, severity=severity)
    return incidents


@router.get("/{incident_id}", response_model=schemas.SafetyIncidentResponse)
async def get_safety_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific safety incident by ID.
    
    **Parameters:**
    - incident_id: ID of the incident
    
    **Returns:**
    Single incident details.
    
    **Errors:**
    - 404: Incident not found
    """
    incident = crud.get_safety_incident(db, incident_id)
    if incident is None:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident


@router.post("/", response_model=schemas.SafetyIncidentResponse, status_code=201)
async def report_safety_incident(
    incident: schemas.SafetyIncidentCreate,
    db: Session = Depends(get_db)
):
    """
    Report a new safety incident (anonymous).
    
    **Request Body:**
    ```json
    {
        "location_name": "5th Ave & Main St",
        "latitude": 40.7128,
        "longitude": -74.0060,
        "incident_type": "Suspicious Activity",
        "description": "Group loitering late at night"
    }
    ```
    
    **Process:**
    1. Analyzes incident type and location history
    2. Calculates risk score (0-100) based on incident patterns
    3. Determines severity level (Low/Medium/High/Critical)
    4. Checks for duplicate nearby reports
    5. Stores incident in database
    6. Sends alerts to subscribed users
    
    **Returns:**
    Created incident with calculated safety data.
    """
    # Check for duplicate nearby reports
    nearby_incidents = crud.get_incidents_by_location(
        db=db,
        latitude=incident.latitude,
        longitude=incident.longitude,
        radius_km=0.5  # 500m radius for duplicates
    )
    
    # If duplicate found, increment report count
    if nearby_incidents:
        for near_incident in nearby_incidents:
            if near_incident.incident_type == incident.incident_type:
                updated = crud.update_incident_report_count(db, near_incident.id)
                return updated
    
    # Calculate safety risk using the service
    risk_data = await safety_risk_service.calculate_safety_risk(
        latitude=incident.latitude,
        longitude=incident.longitude,
        incident_type=incident.incident_type
    )
    
    # Create incident in database
    db_incident = crud.create_safety_incident(
        db=db,
        incident=incident,
        risk_score=risk_data["risk_score"],
        severity=risk_data["severity"]
    )
    
    # Auto-send notifications if severity is High or Critical
    if risk_data["severity"] in ["High", "Critical"]:
        # Get alerts for this location
        alerts = crud.get_safety_alerts_near_location(
            db,
            latitude=incident.latitude,
            longitude=incident.longitude,
            min_severity=risk_data["severity"]
        )
        
        if alerts:
            emails = [alert.email for alert in alerts if alert.email]
            phones = [alert.phone for alert in alerts if alert.phone]
            
            # Send notifications asynchronously
            if emails or phones:
                await notification_service.send_safety_alert(
                    location_name=incident.location_name,
                    incident_type=incident.incident_type,
                    risk_level=risk_data["severity"],
                    risk_score=risk_data["risk_score"],
                    latitude=incident.latitude,
                    longitude=incident.longitude,
                    phone_numbers=phones if phones else None,
                    emails=emails if emails else None
                )
    
    return db_incident


@router.get("/nearby/incidents", response_model=List[schemas.SafetyIncidentResponse])
async def get_nearby_incidents(
    latitude: float = Query(..., ge=-90, le=90, description="Center latitude"),
    longitude: float = Query(..., ge=-180, le=180, description="Center longitude"),
    radius_km: float = Query(5.0, ge=0.1, le=50, description="Search radius in kilometers"),
    db: Session = Depends(get_db)
):
    """
    Get safety incidents near a specific location.
    
    **Query Parameters:**
    - latitude: Center point latitude
    - longitude: Center point longitude
    - radius_km: Search radius in kilometers (default: 5km, max: 50km)
    
    **Returns:**
    List of incidents within the specified radius, ordered by recency and severity.
    """
    incidents = crud.get_incidents_by_location(
        db=db,
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km
    )
    return incidents


@router.post("/safety-score", response_model=schemas.SafetyScoreResponse)
async def calculate_safety_score(
    request: schemas.SafetyScoreRequest
):
    """
    Calculate safety score for a location without reporting an incident.
    
    **Request Body:**
    ```json
    {
        "latitude": 40.7128,
        "longitude": -74.0060,
        "location_name": "Main Street",
        "radius_km": 1.0
    }
    ```
    
    **Returns:**
    Safety score details including score, level, and nearby incidents.
    
    **Example Response:**
    ```json
    {
        "latitude": 40.7128,
        "longitude": -74.0060,
        "location_name": "Main Street",
        "safety_score": 65.0,
        "safety_level": "Medium",
        "nearby_incidents": 5,
        "risk_factors": {
            "theft": 2,
            "suspicious_activity": 3
        },
        "safe_routes_available": true
    }
    ```
    """
    # Calculate safety score using the service
    safety_data = await safety_risk_service.calculate_safety_score(
        latitude=request.latitude,
        longitude=request.longitude,
        radius_km=request.radius_km
    )
    
    return schemas.SafetyScoreResponse(
        latitude=request.latitude,
        longitude=request.longitude,
        location_name=request.location_name,
        safety_score=safety_data["safety_score"],
        safety_level=safety_data["safety_level"],
        nearby_incidents=safety_data["nearby_incidents"],
        risk_factors=safety_data["risk_factors"],
        safe_routes_available=safety_data["safe_routes_available"]
    )


@router.get("/heatmap/data", response_model=schemas.HeatmapResponse)
async def get_heatmap_data(
    latitude: float = Query(..., ge=-90, le=90, description="Center latitude"),
    longitude: float = Query(..., ge=-180, le=180, description="Center longitude"),
    radius_km: float = Query(5.0, ge=0.5, le=50, description="Heatmap radius in kilometers"),
    db: Session = Depends(get_db)
):
    """
    Get heatmap data for visualizing safety risks in an area.
    
    **Query Parameters:**
    - latitude: Center point latitude
    - longitude: Center point longitude
    - radius_km: Heatmap radius in kilometers (default: 5km)
    
    **Returns:**
    Grid of safety intensity points for heatmap visualization.
    """
    heatmap_data = await safety_risk_service.generate_heatmap(
        db=db,
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km
    )
    return heatmap_data


@router.post("/safe-route", response_model=schemas.SafeRouteResponse)
async def calculate_safe_route(
    request: schemas.SafeRouteRequest,
    db: Session = Depends(get_db)
):
    """
    Calculate safest route between two locations.
    
    **Request Body:**
    ```json
    {
        "start_latitude": 40.7128,
        "start_longitude": -74.0060,
        "end_latitude": 40.7580,
        "end_longitude": -73.9855,
        "avoid_incidents": true
    }
    ```
    
    **Returns:**
    Safe route recommendation with waypoints and safety analysis.
    """
    route_data = await safety_risk_service.calculate_safe_route(
        db=db,
        start_lat=request.start_latitude,
        start_lng=request.start_longitude,
        end_lat=request.end_latitude,
        end_lng=request.end_longitude,
        avoid_incidents=request.avoid_incidents
    )
    
    return schemas.SafeRouteResponse(
        start_location=route_data["start_location"],
        end_location=route_data["end_location"],
        route_points=route_data["route_points"],
        estimated_safety_score=route_data["estimated_safety_score"],
        avoided_incidents=route_data["avoided_incidents"],
        recommendation=route_data["recommendation"]
    )


@router.put("/{incident_id}/resolve", response_model=schemas.SafetyIncidentResponse)
async def resolve_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):
    """
    Mark an incident as resolved (deactivate).
    
    **Parameters:**
    - incident_id: ID of the incident to resolve
    
    **Returns:**
    Updated incident with is_active set to false.
    
    **Errors:**
    - 404: Incident not found
    """
    success = crud.deactivate_incident(db, incident_id)
    if not success:
        raise HTTPException(status_code=404, detail="Incident not found")
    
    incident = crud.get_safety_incident(db, incident_id)
    return incident


@router.delete("/{incident_id}")
async def delete_incident(
    incident_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete an incident (admin only).
    
    **Parameters:**
    - incident_id: ID of the incident to delete
    
    **Returns:**
    Success message.
    
    **Errors:**
    - 404: Incident not found
    """
    success = crud.delete_safety_incident(db, incident_id)
    if not success:
        raise HTTPException(status_code=404, detail="Incident not found")
    
    return {
        "message": "Incident deleted successfully",
        "detail": f"Deleted incident with ID {incident_id}"
    }

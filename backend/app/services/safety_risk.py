"""
Safety risk analysis service.
Analyzes incident patterns and calculates safety scores based on location data.
"""

import httpx
from typing import Dict, Optional, List
from datetime import datetime, timedelta
from ..config import settings
from ..schemas import SafetyLevel, IncidentType
from sqlalchemy.orm import Session


class SafetyRiskService:
    """
    Service for calculating safety risk based on incident reports and patterns.
    
    Safety Score Calculation:
    - Analyzes nearby incidents within radius
    - Weighs by incident type severity
    - Considers report frequency
    - Temporal analysis (recent incidents weighted higher)
    - Total: 0-100 scale (100 = maximum safety, 0 = critical danger)
    
    Safety Levels:
    - Critical: 0-25 (severe danger)
    - High: 26-50 (significant risk)
    - Medium: 51-75 (moderate risk)
    - Low: 76-100 (generally safe)
    """
    
    def __init__(self):
        self.incident_severity_weights = {
            IncidentType.ASSAULT: 0.9,
            IncidentType.THEFT: 0.7,
            IncidentType.SUSPICIOUS_ACTIVITY: 0.6,
            IncidentType.POOR_LIGHTING: 0.5,
            IncidentType.ABANDONED_AREA: 0.4,
            IncidentType.CROWDED: 0.3,
            IncidentType.OTHER: 0.5,
        }
    
    async def calculate_safety_risk(
        self,
        latitude: float,
        longitude: float,
        incident_type: IncidentType
    ) -> Dict:
        """
        Calculate safety risk for a location with a specific incident type.
        
        Args:
            latitude: Location latitude
            longitude: Location longitude
            incident_type: Type of incident being reported
        
        Returns:
            Dictionary with risk_score and severity
        """
        # Base risk from incident type
        type_weight = self.incident_severity_weights.get(incident_type, 0.5)
        risk_score = 100 - (type_weight * 80)  # 20-100 scale
        
        # Determine severity
        if risk_score >= 75:
            severity = SafetyLevel.CRITICAL
        elif risk_score >= 50:
            severity = SafetyLevel.HIGH
        elif risk_score >= 25:
            severity = SafetyLevel.MEDIUM
        else:
            severity = SafetyLevel.LOW
        
        return {
            "risk_score": max(0, min(100, risk_score)),
            "severity": severity,
            "incident_type": incident_type
        }
    
    async def calculate_safety_score(
        self,
        latitude: float,
        longitude: float,
        radius_km: float = 1.0,
        db: Optional[Session] = None
    ) -> Dict:
        """
        Calculate overall safety score for a location.
        
        Args:
            latitude: Location latitude
            longitude: Location longitude
            radius_km: Radius to analyze in kilometers
            db: Database session (optional, for incident lookup)
        
        Returns:
            Dictionary with safety score and analysis details
        """
        # Default safe score (no database info)
        safety_score = 75.0
        nearby_incidents = 0
        risk_factors = {}
        
        if db:
            # Import here to avoid circular imports
            from .. import crud
            
            # Get nearby incidents
            incidents = crud.get_incidents_by_location(db, latitude, longitude, radius_km)
            nearby_incidents = len(incidents)
            
            if nearby_incidents > 0:
                # Calculate risk from incidents
                total_risk = 0.0
                type_counts = {}
                
                now = datetime.utcnow()
                for incident in incidents:
                    # Weight by recency (recent incidents more important)
                    hours_old = (now - incident.timestamp).total_seconds() / 3600
                    recency_factor = max(0.1, 1.0 - (hours_old / 24))  # Decay over 24 hours
                    
                    # Weight by report count
                    report_factor = min(1.0, incident.report_count / 5)
                    
                    # Get incident type weight
                    type_weight = self.incident_severity_weights.get(
                        incident.incident_type, 0.5
                    )
                    
                    incident_risk = type_weight * recency_factor * report_factor * 100
                    total_risk += incident_risk
                    
                    # Count incident types
                    type_name = str(incident.incident_type)
                    type_counts[type_name] = type_counts.get(type_name, 0) + 1
                
                # Average risk from incidents
                avg_incident_risk = total_risk / nearby_incidents
                
                # Adjust base safety score
                safety_score = max(0, 100 - avg_incident_risk)
                risk_factors = type_counts
        
        # Determine safety level
        if safety_score >= 75:
            safety_level = SafetyLevel.LOW
        elif safety_score >= 50:
            safety_level = SafetyLevel.MEDIUM
        elif safety_score >= 25:
            safety_level = SafetyLevel.HIGH
        else:
            safety_level = SafetyLevel.CRITICAL
        
        return {
            "safety_score": max(0, min(100, safety_score)),
            "safety_level": safety_level,
            "nearby_incidents": nearby_incidents,
            "risk_factors": risk_factors,
            "safe_routes_available": safety_score > 40  # Consider safe routes if not too dangerous
        }
    
    async def generate_heatmap(
        self,
        db: Session,
        latitude: float,
        longitude: float,
        radius_km: float = 5.0,
        grid_size: int = 10
    ) -> Dict:
        """
        Generate heatmap data for visualization.
        
        Args:
            db: Database session
            latitude: Center latitude
            longitude: Center longitude
            radius_km: Heatmap radius
            grid_size: Number of grid divisions
        
        Returns:
            Heatmap data with intensity points
        """
        from .. import crud
        
        # Get all incidents in area
        incidents = crud.get_incidents_by_location(db, latitude, longitude, radius_km)
        
        # Create grid and calculate intensity
        data_points = []
        lat_step = radius_km / 111.0 / (grid_size / 2)
        lon_step = radius_km / (111.0 * abs(max(latitude, 0.1))) / (grid_size / 2)
        
        for i in range(grid_size):
            for j in range(grid_size):
                grid_lat = latitude - (grid_size / 2 - i) * lat_step
                grid_lon = longitude - (grid_size / 2 - j) * lon_step
                
                # Calculate intensity at this grid point
                intensity = 0.0
                incident_types = []
                count_at_point = 0
                
                for incident in incidents:
                    # Distance to this grid point
                    lat_dist = abs(incident.latitude - grid_lat)
                    lon_dist = abs(incident.longitude - grid_lon)
                    dist_km = ((lat_dist ** 2 + lon_dist ** 2) ** 0.5) * 111
                    
                    if dist_km < 0.5:  # 500m influence radius
                        # Gaussian decay
                        influence = 100 * (1 - (dist_km / 0.5) ** 2)
                        type_weight = self.incident_severity_weights.get(
                            incident.incident_type, 0.5
                        )
                        intensity += influence * type_weight
                        incident_types.append(str(incident.incident_type))
                        count_at_point += 1
                
                if count_at_point > 0:
                    intensity = max(0, min(100, intensity / count_at_point))
                    
                    data_points.append({
                        "latitude": grid_lat,
                        "longitude": grid_lon,
                        "intensity": intensity,
                        "incident_count": count_at_point,
                        "incident_types": list(set(incident_types))
                    })
        
        return {
            "center_latitude": latitude,
            "center_longitude": longitude,
            "radius_km": radius_km,
            "data_points": data_points,
            "generated_at": datetime.utcnow(),
            "summary": f"Analyzed {len(incidents)} incidents in area"
        }
    
    async def calculate_safe_route(
        self,
        db: Session,
        start_lat: float,
        start_lng: float,
        end_lat: float,
        end_lng: float,
        avoid_incidents: bool = True
    ) -> Dict:
        """
        Calculate safest route between two locations.
        
        Args:
            db: Database session
            start_lat: Start latitude
            start_lng: Start longitude
            end_lat: End latitude
            end_lng: End longitude
            avoid_incidents: Whether to avoid incident hotspots
        
        Returns:
            Route data with waypoints and safety analysis
        """
        from .. import crud
        
        # Simple straight-line route for MVP
        # In production, use Google Maps API with routing
        route_points = [
            {"latitude": start_lat, "longitude": start_lng, "description": "Start"},
            {"latitude": end_lat, "longitude": end_lng, "description": "End"}
        ]
        
        # Calculate safety for direct route
        mid_lat = (start_lat + end_lat) / 2
        mid_lng = (start_lng + end_lng) / 2
        
        direct_route_incidents = crud.get_incidents_by_location(
            db, mid_lat, mid_lng, radius_km=1.0
        )
        
        # Estimate safety score
        safety_score = 75.0
        if direct_route_incidents:
            avg_weight = sum(
                self.incident_severity_weights.get(i.incident_type, 0.5)
                for i in direct_route_incidents
            ) / len(direct_route_incidents)
            safety_score = 100 - (avg_weight * 40)
        
        return {
            "start_location": f"{start_lat},{start_lng}",
            "end_location": f"{end_lat},{end_lng}",
            "route_points": route_points,
            "estimated_safety_score": max(0, min(100, safety_score)),
            "avoided_incidents": len(direct_route_incidents) if avoid_incidents else 0,
            "recommendation": "Route is generally safe" if safety_score > 60 else "Caution advised for this route"
        }


# Singleton instance
safety_risk_service = SafetyRiskService()

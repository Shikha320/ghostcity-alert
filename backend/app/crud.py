"""
CRUD operations for database models.
Provides functions for Create, Read, Update, Delete operations.
"""

from sqlalchemy.orm import Session
from sqlalchemy import desc
from typing import List, Optional
from . import models, schemas
from datetime import datetime


# Safety Incident CRUD Operations

def create_safety_incident(
    db: Session,
    incident: schemas.SafetyIncidentCreate,
    risk_score: float,
    severity: str
) -> models.SafetyIncident:
    """
    Create a new safety incident report in the database.
    
    Args:
        db: Database session
        incident: Safety incident data from request
        risk_score: Calculated risk score (0-100)
        severity: Calculated severity level
    
    Returns:
        Created SafetyIncident model instance
    """
    db_incident = models.SafetyIncident(
        location_name=incident.location_name,
        latitude=incident.latitude,
        longitude=incident.longitude,
        incident_type=incident.incident_type,
        severity=severity,
        risk_score=risk_score,
        description=incident.description,
        report_count=1,
        is_active=True,
        timestamp=datetime.utcnow()
    )
    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)
    return db_incident


def get_safety_incident(db: Session, incident_id: int) -> Optional[models.SafetyIncident]:
    """
    Get a single safety incident by ID.
    
    Args:
        db: Database session
        incident_id: ID of the incident
    
    Returns:
        SafetyIncident model instance or None if not found
    """
    return db.query(models.SafetyIncident).filter(models.SafetyIncident.id == incident_id).first()


def get_safety_incidents(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    severity: Optional[str] = None,
    active_only: bool = True
) -> List[models.SafetyIncident]:
    """
    Get a list of safety incidents with optional filtering.
    
    Args:
        db: Database session
        skip: Number of records to skip (for pagination)
        limit: Maximum number of records to return
        severity: Optional filter by severity level
        active_only: Only return active incidents
    
    Returns:
        List of SafetyIncident model instances
    """
    query = db.query(models.SafetyIncident)
    
    # Filter by severity if provided
    if severity:
        query = query.filter(models.SafetyIncident.severity == severity)
    
    # Filter by active status if requested
    if active_only:
        query = query.filter(models.SafetyIncident.is_active == True)
    
    # Order by most recent first
    query = query.order_by(desc(models.SafetyIncident.timestamp))
    
    return query.offset(skip).limit(limit).all()


def get_incidents_by_location(
    db: Session,
    latitude: float,
    longitude: float,
    radius_km: float = 5.0,
    active_only: bool = True
) -> List[models.SafetyIncident]:
    """
    Get safety incidents near a specific location.
    
    Args:
        db: Database session
        latitude: Center latitude
        longitude: Center longitude
        radius_km: Radius in kilometers
        active_only: Only return active incidents
    
    Returns:
        List of SafetyIncident model instances
    """
    # Simplified bounding box calculation
    lat_delta = radius_km / 111.0  # Approximate km per degree latitude
    lon_delta = radius_km / (111.0 * max(abs(float(latitude)), 0.1))  # Adjust for latitude
    
    query = db.query(models.SafetyIncident).filter(
        models.SafetyIncident.latitude.between(latitude - lat_delta, latitude + lat_delta),
        models.SafetyIncident.longitude.between(longitude - lon_delta, longitude + lon_delta)
    )
    
    if active_only:
        query = query.filter(models.SafetyIncident.is_active == True)
    
    return query.order_by(desc(models.SafetyIncident.timestamp)).all()


def update_incident_report_count(db: Session, incident_id: int) -> Optional[models.SafetyIncident]:
    """
    Increment report count for an incident (when duplicate report is received).
    
    Args:
        db: Database session
        incident_id: ID of the incident
    
    Returns:
        Updated SafetyIncident or None if not found
    """
    incident = get_safety_incident(db, incident_id)
    if incident:
        incident.report_count += 1
        # Update timestamp to most recent report
        incident.timestamp = datetime.utcnow()
        db.commit()
        db.refresh(incident)
    return incident


def deactivate_incident(db: Session, incident_id: int) -> bool:
    """
    Mark an incident as resolved/inactive.
    
    Args:
        db: Database session
        incident_id: ID of the incident
    
    Returns:
        True if deactivated, False if not found
    """
    incident = get_safety_incident(db, incident_id)
    if incident:
        incident.is_active = False
        db.commit()
        return True
    return False


def delete_safety_incident(db: Session, incident_id: int) -> bool:
    """
    Delete a safety incident by ID.
    
    Args:
        db: Database session
        incident_id: ID of the incident to delete
    
    Returns:
        True if deleted, False if not found
    """
    incident = get_safety_incident(db, incident_id)
    if incident:
        db.delete(incident)
        db.commit()
        return True
    return False


# Safety Alert CRUD Operations

def create_safety_alert(
    db: Session,
    email: Optional[str] = None,
    phone: Optional[str] = None,
    latitude: float = None,
    longitude: float = None,
    radius_km: float = 5.0,
    min_severity: str = "Medium"
) -> models.SafetyAlert:
    """
    Create a new safety alert subscription.
    
    Args:
        db: Database session
        email: Subscriber email (optional)
        phone: Subscriber phone (optional)
        latitude: Location latitude to monitor
        longitude: Location longitude to monitor
        radius_km: Alert radius in kilometers
        min_severity: Minimum severity to trigger alert
    
    Returns:
        Created SafetyAlert model instance
    """
    db_alert = models.SafetyAlert(
        email=email,
        phone=phone,
        latitude=latitude,
        longitude=longitude,
        radius_km=radius_km,
        min_severity=min_severity,
        is_active=1
    )
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return db_alert


def get_safety_alert(db: Session, alert_id: int) -> Optional[models.SafetyAlert]:
    """Get alert by ID."""
    return db.query(models.SafetyAlert).filter(models.SafetyAlert.id == alert_id).first()


def get_safety_alerts(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    active_only: bool = True
) -> List[models.SafetyAlert]:
    """Get list of safety alerts."""
    query = db.query(models.SafetyAlert)
    
    if active_only:
        query = query.filter(models.SafetyAlert.is_active == 1)
    
    return query.offset(skip).limit(limit).all()


def get_safety_alerts_near_location(
    db: Session,
    latitude: float,
    longitude: float,
    min_severity: str = "Low"
) -> List[models.SafetyAlert]:
    """
    Get safety alerts that should be notified for a location.
    
    Args:
        db: Database session
        latitude: Incident latitude
        longitude: Incident longitude
        min_severity: Incident severity level
    
    Returns:
        List of alerts within radius
    """
    # Severity order: Low < Medium < High < Critical
    severity_order = {"Low": 0, "Medium": 1, "High": 2, "Critical": 3}
    event_severity_level = severity_order.get(min_severity, 0)
    
    alerts = db.query(models.SafetyAlert).filter(
        models.SafetyAlert.is_active == 1
    ).all()
    
    # Filter alerts within radius and matching severity
    matching_alerts = []
    for alert in alerts:
        # Calculate approximate distance (simplified)
        lat_diff = abs(alert.latitude - latitude)
        lon_diff = abs(alert.longitude - longitude)
        approx_dist_km = ((lat_diff ** 2 + lon_diff ** 2) ** 0.5) * 111  # Rough km conversion
        
        alert_severity_level = severity_order.get(alert.min_severity, 0)
        
        if approx_dist_km <= alert.radius_km and event_severity_level >= alert_severity_level:
            matching_alerts.append(alert)
    
    return matching_alerts


def delete_safety_alert(db: Session, alert_id: int) -> bool:
    """Delete safety alert."""
    alert = get_safety_alert(db, alert_id)
    if alert:
        db.delete(alert)
        db.commit()
        return True
    return False


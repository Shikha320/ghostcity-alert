"""
Pydantic schemas for request/response validation.
Defines the data structures for API input and output.
"""

from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional
from enum import Enum


class SafetyLevel(str, Enum):
    """Enum for safety severity levels."""
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class IncidentType(str, Enum):
    """Enum for incident types."""
    THEFT = "Theft"
    ASSAULT = "Assault"
    SUSPICIOUS_ACTIVITY = "Suspicious Activity"
    POOR_LIGHTING = "Poor Lighting"
    ABANDONED_AREA = "Abandoned Area"
    CROWDED = "Crowded"
    OTHER = "Other"


# Safety Incident Schemas

class SafetyIncidentBase(BaseModel):
    """Base schema with common safety incident fields."""
    location_name: str = Field(..., description="Name of the location")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude coordinate")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude coordinate")
    incident_type: IncidentType
    description: Optional[str] = Field(None, description="Additional details")


class SafetyIncidentCreate(SafetyIncidentBase):
    """
    Schema for reporting a new safety incident.
    Severity is calculated automatically from incident type and location context.
    """
    pass


class SafetyIncidentResponse(SafetyIncidentBase):
    """
    Schema for safety incident responses.
    Includes all fields including calculated safety data.
    """
    id: int
    severity: SafetyLevel
    risk_score: float = Field(..., ge=0, le=100, description="Risk score (0-100)")
    timestamp: datetime
    report_count: int
    is_active: bool
    
    class Config:
        from_attributes = True  # Enables ORM mode for SQLAlchemy models


class SafetyIncidentUpdate(BaseModel):
    """Schema for updating safety incident."""
    description: Optional[str] = None
    is_active: Optional[bool] = None


# Safety Score Calculation Schemas

class SafetyScoreRequest(BaseModel):
    """Request schema for calculating safety score."""
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    location_name: Optional[str] = Field(None)
    radius_km: float = Field(default=1.0, ge=0.1, le=10)


class SafetyScoreResponse(BaseModel):
    """Response schema for safety score calculation."""
    latitude: float
    longitude: float
    location_name: Optional[str]
    safety_score: float = Field(..., ge=0, le=100, description="Safety score (0-100, higher is safer)")
    safety_level: SafetyLevel
    nearby_incidents: int
    risk_factors: dict = Field(default_factory=dict, description="Breakdown of risk factors")
    safe_routes_available: bool


# Heatmap Data Schemas

class HeatmapPoint(BaseModel):
    """Single point in heatmap data."""
    latitude: float
    longitude: float
    intensity: float = Field(..., ge=0, le=100, description="Danger intensity 0-100")
    incident_count: int
    incident_types: list[str]


class HeatmapResponse(BaseModel):
    """Response schema for heatmap data."""
    center_latitude: float
    center_longitude: float
    radius_km: float
    data_points: list[HeatmapPoint]
    generated_at: datetime
    summary: str


# Safe Route Schemas

class SafeRouteRequest(BaseModel):
    """Request for calculating safe route."""
    start_latitude: float = Field(..., ge=-90, le=90)
    start_longitude: float = Field(..., ge=-180, le=180)
    end_latitude: float = Field(..., ge=-90, le=90)
    end_longitude: float = Field(..., ge=-180, le=180)
    avoid_incidents: bool = Field(default=True)


class SafeRouteResponse(BaseModel):
    """Response with safe route data."""
    start_location: str
    end_location: str
    route_points: list[dict]
    estimated_safety_score: float
    avoided_incidents: int
    recommendation: str


# Authentication Schemas (Optional)

class UserBase(BaseModel):
    """Base user schema."""
    email: str = Field(..., description="User email")
    username: str = Field(..., min_length=3, max_length=50)


class UserCreate(UserBase):
    """Schema for user registration."""
    password: str = Field(..., min_length=8, description="User password")


class UserResponse(UserBase):
    """Schema for user responses."""
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class Token(BaseModel):
    """Schema for JWT token response."""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for decoded token data."""
    username: Optional[str] = None


class UserLogin(BaseModel):
    """Schema for user login."""
    username: str
    password: str


# General Response Schemas

class MessageResponse(BaseModel):
    """Generic message response."""
    message: str
    detail: Optional[str] = None


class ErrorResponse(BaseModel):
    """Error response schema."""
    error: str
    detail: Optional[str] = None
    status_code: int


# Alert Subscription Schemas

class AlertSubscriptionBase(BaseModel):
    """Base schema for alert subscriptions."""
    email: Optional[str] = Field(None, description="Email for alerts")
    phone: Optional[str] = Field(None, description="Phone number for SMS alerts (+1234567890)")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude to monitor")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude to monitor")
    radius_km: float = Field(5.0, ge=0.1, le=50, description="Alert radius in km")
    min_severity: str = Field("Medium", description="Minimum severity (Low/Medium/High/Critical)")


class AlertSubscriptionCreate(AlertSubscriptionBase):
    """Schema for creating alert subscription."""
    pass


class AlertSubscriptionResponse(AlertSubscriptionBase):
    """Schema for alert subscription response."""
    id: int
    is_active: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


class AlertSubscriptionUpdate(BaseModel):
    """Schema for updating alert subscription."""
    email: Optional[str] = None
    phone: Optional[str] = None
    radius_km: Optional[float] = None
    min_severity: Optional[str] = None
    is_active: Optional[bool] = None


# Notification Schemas

class NotificationTest(BaseModel):
    """Schema for testing notifications."""
    email: Optional[str] = Field(None, description="Email to test")
    phone: Optional[str] = Field(None, description="Phone to test SMS")


class NotificationResult(BaseModel):
    """Schema for notification results."""
    sms_sent: int = 0
    sms_failed: int = 0
    emails_sent: int = 0
    emails_failed: int = 0
    message: str = "Notifications processed"


from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, List
from datetime import datetime
from enum import Enum

# Enums
class ToneEnum(str, Enum):
    SOFT = "soft"
    HONEST = "honest"
    ROAST = "roast"

class DifficultyEnum(int, Enum):
    BEGINNER = 1
    EASY = 2
    INTERMEDIATE = 3
    ADVANCED = 4
    EXPERT = 5

class ThemeEnum(str, Enum):
    LIGHT = "light"
    DARK = "dark"

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    theme: Optional[ThemeEnum] = None
    email_notifications: Optional[bool] = None

class UserResponse(UserBase):
    id: int
    is_active: bool
    is_verified: bool
    theme: str
    email_notifications: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[int] = None

# Idea Schemas
class IdeaBase(BaseModel):
    title: str = Field(..., max_length=500)
    description: str
    domain: Optional[str] = None
    difficulty: Optional[int] = Field(None, ge=1, le=5)
    constraints: Optional[str] = None

class IdeaGenerate(BaseModel):
    domain: str
    difficulty: int = Field(..., ge=1, le=5)
    constraints: Optional[str] = None
    count: int = Field(3, ge=1, le=5)

class IdeaCreate(IdeaBase):
    hook: Optional[str] = None
    tech_stack: Optional[List[str]] = None
    features: Optional[List[str]] = None
    target_audience: Optional[str] = None
    workspace_id: Optional[int] = None

class IdeaUpdate(BaseModel):
    title: Optional[str] = Field(None, max_length=500)
    description: Optional[str] = None
    tech_stack: Optional[List[str]] = None
    features: Optional[List[str]] = None
    is_public: Optional[bool] = None

class IdeaResponse(IdeaBase):
    id: int
    user_id: int
    workspace_id: Optional[int]
    hook: Optional[str]
    tech_stack: Optional[List[str]]
    features: Optional[List[str]]
    target_audience: Optional[str]
    is_generated: bool
    is_public: bool
    version: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class IdeaGenerateResponse(BaseModel):
    ideas: List[IdeaResponse]

# Rating Schemas
class RatingCreate(BaseModel):
    idea_description: str = Field(..., min_length=10)
    idea_id: Optional[int] = None

class RatingResponse(BaseModel):
    id: int
    idea_id: int
    overall_score: int
    feasibility_score: int
    innovation_score: int
    market_score: int
    scalability_score: int
    impact_score: int
    verdict: str
    confidence: float
    created_at: datetime
    
    class Config:
        from_attributes = True

# Critique Schemas
class CritiqueCreate(BaseModel):
    idea_description: str = Field(..., min_length=10)
    tone: ToneEnum
    idea_id: Optional[int] = None

class CritiqueResponse(BaseModel):
    id: int
    idea_id: int
    tone: str
    strengths: List[str]
    weaknesses: List[str]
    risks: List[str]
    improvements: List[str]
    market_analysis: Optional[str]
    competitor_notes: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Workspace Schemas
class WorkspaceBase(BaseModel):
    name: str = Field(..., max_length=255)
    description: Optional[str] = None
    is_public: bool = False

class WorkspaceCreate(WorkspaceBase):
    pass

class WorkspaceUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    is_public: Optional[bool] = None

class WorkspaceResponse(WorkspaceBase):
    id: int
    owner_id: int
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        from_attributes = True

class WorkspaceInvite(BaseModel):
    email: EmailStr
    role: str = Field("member", pattern="^(admin|member|viewer)$")

# Version Schemas
class IdeaVersionResponse(BaseModel):
    id: int
    version_number: int
    title: str
    description: str
    tech_stack: Optional[List[str]]
    change_summary: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Pagination
class PaginatedResponse(BaseModel):
    items: List[dict]
    total: int
    page: int
    page_size: int
    total_pages: int

# Analytics
class UserAnalytics(BaseModel):
    total_ideas: int
    total_ratings: int
    total_critiques: int
    average_rating: float
    most_used_domain: Optional[str]
    ideas_by_domain: dict
    rating_trend: List[dict]

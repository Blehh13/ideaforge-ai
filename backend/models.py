from sqlalchemy import Column, Integer, String, Text, DateTime, Float, Boolean, ForeignKey, JSON, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base
import enum

class ToneEnum(enum.Enum):
    SOFT = "soft"
    HONEST = "honest"
    ROAST = "roast"

class DifficultyEnum(enum.Enum):
    BEGINNER = 1
    EASY = 2
    INTERMEDIATE = 3
    ADVANCED = 4
    EXPERT = 5

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    username = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255))
    is_active = Column(Boolean, default=True)
    is_verified = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Preferences
    theme = Column(String(20), default="light")  # light, dark
    email_notifications = Column(Boolean, default=True)
    
    # Relationships
    ideas = relationship("Idea", back_populates="user", cascade="all, delete-orphan")
    ratings = relationship("Rating", back_populates="user", cascade="all, delete-orphan")
    critiques = relationship("Critique", back_populates="user", cascade="all, delete-orphan")
    workspaces = relationship("Workspace", back_populates="owner", cascade="all, delete-orphan")

class Idea(Base):
    __tablename__ = "ideas"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    workspace_id = Column(Integer, ForeignKey("workspaces.id"), nullable=True)
    
    # Idea content
    title = Column(String(500), nullable=False)
    hook = Column(String(500))
    description = Column(Text, nullable=False)
    domain = Column(String(100), index=True)
    difficulty = Column(Integer)
    constraints = Column(Text)
    
    # Generated metadata
    tech_stack = Column(JSON)  # List of technologies
    features = Column(JSON)  # List of features
    target_audience = Column(String(500))
    
    # ML embeddings for similarity search
    embedding = Column(JSON)  # Vector embedding
    
    # Metadata
    is_generated = Column(Boolean, default=True)  # True if AI-generated, False if user-submitted
    is_public = Column(Boolean, default=False)
    version = Column(Integer, default=1)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="ideas")
    workspace = relationship("Workspace", back_populates="ideas")
    ratings = relationship("Rating", back_populates="idea", cascade="all, delete-orphan")
    critiques = relationship("Critique", back_populates="idea", cascade="all, delete-orphan")
    versions = relationship("IdeaVersion", back_populates="idea", cascade="all, delete-orphan")

class Rating(Base):
    __tablename__ = "ratings"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    
    # Overall score
    overall_score = Column(Integer, nullable=False)  # 0-100
    
    # Category scores
    feasibility_score = Column(Integer, nullable=False)
    innovation_score = Column(Integer, nullable=False)
    market_score = Column(Integer, nullable=False)
    scalability_score = Column(Integer, nullable=False)
    impact_score = Column(Integer, nullable=False)
    
    # AI-generated verdict
    verdict = Column(Text)
    confidence = Column(Float)  # 0.0-1.0
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="ratings")
    idea = relationship("Idea", back_populates="ratings")

class Critique(Base):
    __tablename__ = "critiques"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    
    # Tone used
    tone = Column(Enum(ToneEnum), nullable=False)
    
    # Categorized feedback
    strengths = Column(JSON)  # List of strings
    weaknesses = Column(JSON)  # List of strings
    risks = Column(JSON)  # List of strings
    improvements = Column(JSON)  # List of strings
    
    # Additional insights
    market_analysis = Column(Text)
    competitor_notes = Column(Text)
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    user = relationship("User", back_populates="critiques")
    idea = relationship("Idea", back_populates="critiques")

class Workspace(Base):
    __tablename__ = "workspaces"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    name = Column(String(255), nullable=False)
    description = Column(Text)
    is_public = Column(Boolean, default=False)
    
    # Settings
    settings = Column(JSON)  # Workspace preferences
    
    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    owner = relationship("User", back_populates="workspaces")
    ideas = relationship("Idea", back_populates="workspace", cascade="all, delete-orphan")
    members = relationship("WorkspaceMember", back_populates="workspace", cascade="all, delete-orphan")

class WorkspaceMember(Base):
    __tablename__ = "workspace_members"
    
    id = Column(Integer, primary_key=True, index=True)
    workspace_id = Column(Integer, ForeignKey("workspaces.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    role = Column(String(50), default="member")  # owner, admin, member, viewer
    joined_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    workspace = relationship("Workspace", back_populates="members")

class IdeaVersion(Base):
    __tablename__ = "idea_versions"
    
    id = Column(Integer, primary_key=True, index=True)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    
    version_number = Column(Integer, nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=False)
    tech_stack = Column(JSON)
    
    # Change metadata
    changed_by = Column(Integer, ForeignKey("users.id"))
    change_summary = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    idea = relationship("Idea", back_populates="versions")

class Collaboration(Base):
    __tablename__ = "collaborations"
    
    id = Column(Integer, primary_key=True, index=True)
    workspace_id = Column(Integer, ForeignKey("workspaces.id"), nullable=False)
    idea_id = Column(Integer, ForeignKey("ideas.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Real-time session data
    session_id = Column(String(255), unique=True)
    is_active = Column(Boolean, default=True)
    last_activity = Column(DateTime(timezone=True), server_default=func.now())
    
    # Cursor position for real-time editing
    cursor_position = Column(JSON)

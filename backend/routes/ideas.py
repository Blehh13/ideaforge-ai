from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, desc
from typing import List, Optional

from database import get_db
from models import User, Idea, IdeaVersion
from schemas import (
    IdeaGenerate, IdeaCreate, IdeaUpdate, IdeaResponse,
    IdeaGenerateResponse, IdeaVersionResponse
)
from auth import get_current_active_user
from services.ml.idea_generator import idea_generator
from middleware.rate_limiter import limiter, get_ml_rate_limit, get_standard_rate_limit

router = APIRouter(prefix="/api/ideas", tags=["ideas"])

@router.post("/generate", response_model=IdeaGenerateResponse)
@limiter.limit(get_ml_rate_limit())
async def generate_ideas(
    request: IdeaGenerate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Generate project ideas using ML."""
    
    # Generate ideas using ML service
    generated_ideas = await idea_generator.generate_ideas(
        domain=request.domain,
        difficulty=request.difficulty,
        constraints=request.constraints,
        count=request.count
    )
    
    # Save ideas to database
    saved_ideas = []
    for idea_data in generated_ideas:
        new_idea = Idea(
            user_id=current_user.id,
            title=idea_data.get("title", ""),
            hook=idea_data.get("hook", ""),
            description=idea_data.get("description", ""),
            domain=request.domain,
            difficulty=request.difficulty,
            constraints=request.constraints,
            tech_stack=idea_data.get("tech_stack", []),
            features=idea_data.get("features", []),
            target_audience=idea_data.get("target_audience", ""),
            is_generated=True
        )
        db.add(new_idea)
        saved_ideas.append(new_idea)
    
    await db.commit()
    
    # Refresh all ideas
    for idea in saved_ideas:
        await db.refresh(idea)
    
    return {"ideas": saved_ideas}

@router.post("/", response_model=IdeaResponse, status_code=status.HTTP_201_CREATED)
@limiter.limit(get_standard_rate_limit())
async def create_idea(
    idea_data: IdeaCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new idea manually."""
    
    new_idea = Idea(
        user_id=current_user.id,
        title=idea_data.title,
        hook=idea_data.hook,
        description=idea_data.description,
        domain=idea_data.domain,
        difficulty=idea_data.difficulty,
        constraints=idea_data.constraints,
        tech_stack=idea_data.tech_stack,
        features=idea_data.features,
        target_audience=idea_data.target_audience,
        workspace_id=idea_data.workspace_id,
        is_generated=False
    )
    
    db.add(new_idea)
    await db.commit()
    await db.refresh(new_idea)
    
    return new_idea

@router.get("/", response_model=List[IdeaResponse])
@limiter.limit(get_standard_rate_limit())
async def list_ideas(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    domain: Optional[str] = None,
    workspace_id: Optional[int] = None,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """List user's ideas with pagination and filtering."""
    
    query = select(Idea).where(Idea.user_id == current_user.id)
    
    if domain:
        query = query.where(Idea.domain == domain)
    
    if workspace_id:
        query = query.where(Idea.workspace_id == workspace_id)
    
    query = query.order_by(desc(Idea.created_at)).offset(skip).limit(limit)
    
    result = await db.execute(query)
    ideas = result.scalars().all()
    
    return ideas

@router.get("/{idea_id}", response_model=IdeaResponse)
@limiter.limit(get_standard_rate_limit())
async def get_idea(
    idea_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get a specific idea."""
    
    result = await db.execute(
        select(Idea).where(
            Idea.id == idea_id,
            Idea.user_id == current_user.id
        )
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Idea not found"
        )
    
    return idea

@router.put("/{idea_id}", response_model=IdeaResponse)
@limiter.limit(get_standard_rate_limit())
async def update_idea(
    idea_id: int,
    idea_update: IdeaUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Update an idea."""
    
    result = await db.execute(
        select(Idea).where(
            Idea.id == idea_id,
            Idea.user_id == current_user.id
        )
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Idea not found"
        )
    
    # Create version before updating
    version = IdeaVersion(
        idea_id=idea.id,
        version_number=idea.version,
        title=idea.title,
        description=idea.description,
        tech_stack=idea.tech_stack,
        changed_by=current_user.id
    )
    db.add(version)
    
    # Update idea
    if idea_update.title is not None:
        idea.title = idea_update.title
    if idea_update.description is not None:
        idea.description = idea_update.description
    if idea_update.tech_stack is not None:
        idea.tech_stack = idea_update.tech_stack
    if idea_update.features is not None:
        idea.features = idea_update.features
    if idea_update.is_public is not None:
        idea.is_public = idea_update.is_public
    
    idea.version += 1
    
    await db.commit()
    await db.refresh(idea)
    
    return idea

@router.delete("/{idea_id}", status_code=status.HTTP_204_NO_CONTENT)
@limiter.limit(get_standard_rate_limit())
async def delete_idea(
    idea_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete an idea."""
    
    result = await db.execute(
        select(Idea).where(
            Idea.id == idea_id,
            Idea.user_id == current_user.id
        )
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Idea not found"
        )
    
    await db.delete(idea)
    await db.commit()
    
    return None

@router.get("/{idea_id}/versions", response_model=List[IdeaVersionResponse])
@limiter.limit(get_standard_rate_limit())
async def get_idea_versions(
    idea_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get version history for an idea."""
    
    # Verify idea ownership
    result = await db.execute(
        select(Idea).where(
            Idea.id == idea_id,
            Idea.user_id == current_user.id
        )
    )
    idea = result.scalar_one_or_none()
    
    if not idea:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Idea not found"
        )
    
    # Get versions
    result = await db.execute(
        select(IdeaVersion)
        .where(IdeaVersion.idea_id == idea_id)
        .order_by(desc(IdeaVersion.version_number))
    )
    versions = result.scalars().all()
    
    return versions

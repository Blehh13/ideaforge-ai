from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from database import get_db
from models import User, Idea, Critique
from schemas import CritiqueCreate, CritiqueResponse
from auth import get_current_active_user
from services.ml.critique_engine import critique_engine
from middleware.rate_limiter import limiter, get_ml_rate_limit

router = APIRouter(prefix="/api/critiques", tags=["critiques"])

@router.post("/", response_model=CritiqueResponse, status_code=status.HTTP_201_CREATED)
@limiter.limit(get_ml_rate_limit())
async def critique_idea(
    request: CritiqueCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get AI critique for an idea with specified tone."""
    
    # Generate critique using ML service
    critique_data = await critique_engine.critique_idea(
        idea_description=request.idea_description,
        tone=request.tone.value
    )
    
    # If idea_id is provided, verify it exists and belongs to user
    idea_id = request.idea_id
    if idea_id:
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
    else:
        # Create a new idea from the description
        new_idea = Idea(
            user_id=current_user.id,
            title="Untitled Idea",
            description=request.idea_description,
            is_generated=False
        )
        db.add(new_idea)
        await db.flush()
        idea_id = new_idea.id
    
    # Create critique record
    new_critique = Critique(
        user_id=current_user.id,
        idea_id=idea_id,
        tone=request.tone,
        strengths=critique_data["strengths"],
        weaknesses=critique_data["weaknesses"],
        risks=critique_data["risks"],
        improvements=critique_data["improvements"],
        market_analysis=critique_data.get("market_analysis"),
        competitor_notes=critique_data.get("competitor_notes")
    )
    
    db.add(new_critique)
    await db.commit()
    await db.refresh(new_critique)
    
    return new_critique

@router.get("/{idea_id}", response_model=CritiqueResponse)
@limiter.limit("30/minute")
async def get_critique(
    idea_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get critique for a specific idea."""
    
    result = await db.execute(
        select(Critique)
        .join(Idea)
        .where(
            Critique.idea_id == idea_id,
            Idea.user_id == current_user.id
        )
        .order_by(Critique.created_at.desc())
    )
    critique = result.scalar_one_or_none()
    
    if not critique:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Critique not found for this idea"
        )
    
    return critique

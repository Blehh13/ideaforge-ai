from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from database import get_db
from models import User, Idea, Rating
from schemas import RatingCreate, RatingResponse
from auth import get_current_active_user
from services.ml.idea_rater import idea_rater
from middleware.rate_limiter import limiter, get_ml_rate_limit

router = APIRouter(prefix="/api/ratings", tags=["ratings"])

@router.post("/", response_model=RatingResponse, status_code=status.HTTP_201_CREATED)
@limiter.limit(get_ml_rate_limit())
async def rate_idea(
    request: RatingCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Rate an idea using ML model."""
    
    # Generate rating using ML service
    rating_data = await idea_rater.rate_idea(request.idea_description)
    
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
    
    # Create rating record
    new_rating = Rating(
        user_id=current_user.id,
        idea_id=idea_id,
        overall_score=rating_data["overall_score"],
        feasibility_score=rating_data["feasibility_score"],
        innovation_score=rating_data["innovation_score"],
        market_score=rating_data["market_score"],
        scalability_score=rating_data["scalability_score"],
        impact_score=rating_data["impact_score"],
        verdict=rating_data["verdict"],
        confidence=rating_data["confidence"]
    )
    
    db.add(new_rating)
    await db.commit()
    await db.refresh(new_rating)
    
    return new_rating

@router.get("/{idea_id}", response_model=RatingResponse)
@limiter.limit("30/minute")
async def get_rating(
    idea_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get rating for a specific idea."""
    
    result = await db.execute(
        select(Rating)
        .join(Idea)
        .where(
            Rating.idea_id == idea_id,
            Idea.user_id == current_user.id
        )
        .order_by(Rating.created_at.desc())
    )
    rating = result.scalar_one_or_none()
    
    if not rating:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Rating not found for this idea"
        )
    
    return rating

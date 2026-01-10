from pydantic import BaseModel, Field
from enum import Enum

class AdvisorPersonality(str, Enum):
    GRANDPA = "wild grandfather"
    WOLF = "wall street"
    ROBOT = "robot"

class CryptoRequest(BaseModel):
    coin: str = Field(..., min_length=2, description="Simbolo moneta (es. BTC)")
    quantity: float = Field(..., gt=0, description="Quantità posseduta")

class WalletResponse(BaseModel):
    assets_analyzed: int
    total_portfolio_value: float

class AIResponse(BaseModel):
    portfolio_value: float
    ai_advice: str
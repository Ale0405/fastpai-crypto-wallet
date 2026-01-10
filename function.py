from fastapi import Depends, HTTPException
from fastapi.security import APIKeyHeader
from dotenv import load_dotenv
import os
import httpx
import json
from datetime import datetime
import google.generativeai as genai
from classes import AdvisorPersonality

load_dotenv()

KEY_HEADER_ADMIN = "X-Admin-Key"

KEY_HEADER_USER = "X-User-Key"

api_key_admin_header = APIKeyHeader(name=KEY_HEADER_ADMIN, auto_error=False, description="Key Admin")
api_key_user_header = APIKeyHeader(name=KEY_HEADER_USER, auto_error=False, description="Key User")

def check_api_admin_key(api_key_admin: str = Depends(api_key_admin_header)):
    if api_key_admin is None:
        raise HTTPException(
            status_code = 401,
            detail = "Api key admin is missing!",
        )
    env_key = os.getenv("ADMIN_KEY")
    if api_key_admin != env_key:
        raise HTTPException(
            status_code=403,
            detail = "Invalid api key admin!",
        )
    
    return api_key_admin

def check_api_user_key(api_key_user: str = Depends(api_key_user_header)):
    if api_key_user is None:
        raise HTTPException(
            status_code = 401,
            detail= "Api key user is missing",
        )
    env_key = os.getenv("USER_KEY")
    if api_key_user != env_key:
        raise HTTPException(
            status_code = 403,
            detail = "Invalid api key user!",
        )
    return api_key_user


async def wallet_check(coin_symbol: str, qty: float, target_currency: str = "USDT"):
    symbol = f"{coin_symbol.upper()}{target_currency.upper()}"
    
    URL = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol}"
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(URL)
            response.raise_for_status()
            
            data = response.json()
            
            single_price = float(data["price"])
            
            total_value = single_price * qty
            
            return coin_symbol, single_price, total_value
        
        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="Binance is offline!")
        except httpx.HTTPStatusError:
            raise HTTPException(status_code=400, detail=f"Coin '{coin_symbol}' not found on Binance.")

async def save_file(data: dict):
    data["timestamp"] = datetime.now().isoformat()
    
    with open("wallet_history.jsonl", "a") as f:
        f.write(json.dumps(data) + "\n")
    
    return data

async def analyze_portfolio_with_ai(portfolio_text: str, personality: AdvisorPersonality = AdvisorPersonality.GRANDPA):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "AI Analysis not available (Missing Key)."
    try:
        genai.configure(api_key=api_key) # type: ignore
        
        model = genai.GenerativeModel("models/gemini-2.5-flash") # type: ignore
        
        prompts_map = {
            AdvisorPersonality.GRANDPA: f"""
                You are a wise and prudent farmer grandfather.
                He uses agricultural metaphors ("don't lay all the eggs...", "he who sows the wind...").
                He advises against unnecessary risks. Max 3 lines.
                Data: {portfolio_text}
            """,
            AdvisorPersonality.WOLF: f"""
                You are an aggressive Wall Street wolf.
                Use terms like "HODL", "To the Moon", "Paper Hands".
                Push for extreme risk. Max 3 lines.
                Data: {portfolio_text}
            """,
            AdvisorPersonality.ROBOT: f"""
                You are a cold analytical AI.
                Answer ONLY with data, percentages and binary logic.
                No emotion. Max 3 lines.
                Data: {portfolio_text}
            """
        }
        selected_prompt = prompts_map[personality]
        response = await model.generate_content_async(selected_prompt)
        return response.text
    
    except Exception as e:
        return f"AI Error: {str(e)}"
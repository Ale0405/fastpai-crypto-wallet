from fastapi import FastAPI, Depends, BackgroundTasks, Query
from function import check_api_admin_key, wallet_check, save_file, analyze_portfolio_with_ai
from classes import CryptoRequest, WalletResponse, AIResponse, AdvisorPersonality
from typing import List

app = FastAPI()

@app.post("/wallet/calculate/", response_model=WalletResponse, dependencies=[Depends(check_api_admin_key)])
async def crypto_user(
    crypto_request: List[CryptoRequest],
    background_tasks: BackgroundTasks,
    target_currency: str = Query("USDT", min_length=3, max_length=4),
):
    total_usd = 0.0
    
    for money in crypto_request:
        _, _, partial_total = await wallet_check(money.coin, money.quantity, target_currency)
        
        total_usd += partial_total

    record = {
        "assets_analyzed": len(crypto_request),
        "total_portfolio_value": total_usd,
        "coins": [item.coin for item in crypto_request]
    }
    
    background_tasks.add_task(save_file, record)
    
    return WalletResponse(
        assets_analyzed = len(crypto_request),
        total_portfolio_value = total_usd
    )
    
@app.post("/wallet/advisor/", response_model=AIResponse, dependencies=[Depends(check_api_admin_key)])
async def AI_response(
    crypto_request: List[CryptoRequest],
    target_currency: str = Query("USDT", min_length=3, max_length=4),
    target_personality: AdvisorPersonality = AdvisorPersonality.GRANDPA
):
    total_val = 0.0
    
    portfolio_text = f"Analisi Portafoglio in {target_currency}:\n"
    
    for money in crypto_request:
        _, _, partial = await wallet_check(money.coin, money.quantity, target_currency)
        
        total_val += partial
        
        portfolio_text += f"- {money.quantity} {money.coin} (Valore: {partial:.2f})\n"
        
    ai_advice_text = await analyze_portfolio_with_ai(portfolio_text, target_personality)
    
    return AIResponse(
        portfolio_value=total_val,
        ai_advice=ai_advice_text
    )
from fastapi import FastAPI, Depends
from function import check_api_admin_key, wallet_check
from classes import CryptoRequest, WalletResponse
from typing import List

app = FastAPI()

@app.post("/wallet/calculate/", response_model=WalletResponse, dependencies=[Depends(check_api_admin_key)])
async def crypto_user(
    crypto_request: List[CryptoRequest]
):
    total_usd = 0.0
    
    for money in crypto_request:
        _, _, partial_total = await wallet_check(money.coin, money.quantity)
        
        total_usd += partial_total

    return WalletResponse(
        assets_analyzed = len(crypto_request),
        total_portfolio_value = total_usd
    )
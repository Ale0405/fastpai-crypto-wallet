# 💰 API_CHECK_VALUE_WITH_GOOGLE
> A high-performance FastAPI service that simulates portfolio valuation using real-time Binance market data and use the API of Gemini for resposne with 3 different personality.

This application provides a robust backend to calculate the total value of cryptocurrency holdings by interfacing with Binance datasets, demonstrating best practices in asynchronous Python development.

## 🚀 Key Features
* **AI Generative** Use of gemini 2-5.flash for improve the response with a personality.
* **Asynchronous Processing:** Leverages Python's `async/await` to handle concurrent requests without blocking the event loop.
* **FastAPI Framework:** High-performance web framework for building APIs with Python 3.10+.
* **Dependency Injection:** Uses FastAPI's `Depends` for clean, modular, and testable code.
* **Data Validation:** Strict type checking and data validation using **Pydantic** models.

## 🛠️ Tech Stack
* **AI** Gemini
* **Backend:** FastAPI
* **Data Models:** Pydantic
* **Server:** Uvicorn
* **Environment Management:** python-dotenv

## 📋 Getting Started

### Prerequisites
* Python 3.10 or higher
* A Binance API Key (stored in your `.env` file)
* Create a API KEY for use the AI.

### Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/yourusername/api-check-value.git](https://github.com/yourusername/api-check-value.git)
   cd api-check-value
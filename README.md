# Real-Time Stock Prediction - Academic / Practice Project

> Complex trending-topic practice project for learning time-series ML. Educational only - not financial advice and not for trading decisions.

## Overview
A system that fetches recent stock prices, engineers technical features and forecasts short-term movement with an LSTM model, visualised on a live dashboard concept.

## Problem
Stock prices are noisy and influenced by news and sentiment. This project explores how sequence models learn temporal patterns and where they fail.

## Features
- Historical OHLCV data loading (yfinance concept)
- Technical indicators: moving averages, RSI, returns, volatility
- Sliding-window sequences for LSTM training
- Train/test split by time (no leakage) and scaling
- Evaluation: RMSE, MAE and directional accuracy vs naive baseline
- Real-time chart concept with periodic data refresh

## Tech stack
Python, pandas, NumPy, scikit-learn, TensorFlow/Keras LSTM, yfinance concepts, Streamlit/React dashboard

## Architecture
Market data API -> feature engineering -> sequence windows -> LSTM model -> forecast -> dashboard chart with actual vs predicted. predict.py contains starter feature logic.

## Setup
1. Clone the repository.
2. Run starter feature logic: python predict.py
3. For the full version: pip install yfinance pandas scikit-learn tensorflow, fetch a ticker's history and train the LSTM.

## Future scope
- Sentiment features from news headlines
- Transformer/Temporal Fusion models
- Backtesting framework with transaction costs

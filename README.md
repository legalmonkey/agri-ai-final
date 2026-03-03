🌾 AgriAI – AI & IoT Powered Agricultural Intelligence Platform

Deployed link: https://agri-ai-4farmer.vercel.app/
Repository Link: https://github.com/legalmonkey/agri-ai-final

AgriAI is an end-to-end agricultural decision-support system that combines Machine Learning, IoT, Conversational AI, and Agri-Commerce into one unified ecosystem for Indian farmers.

It transforms raw agricultural data into actionable, field-level intelligence.

🚜 Problem Statement

Indian farming often relies on intuition rather than real-time, data-driven insights.

Limited access to predictive analytics and localized decision tools leads to:

Inconsistent crop yields

Water mismanagement

Suboptimal fertilizer use

Financial losses from underperforming harvests

There exists a gap between agricultural data availability and farmer-accessible intelligence systems.

🎯 Our Solution

AgriAI integrates:

30+ years of historical yield & weather data

10-year NASA-POWER climate layers

Real-time IoT sensor inputs

Hybrid ML yield modeling

FAO-56 irrigation science

AI-powered chatbot interface

Integrated agri marketplace

The platform delivers:

📈 District & plot-level yield predictions

💧 7-day irrigation plans

🌱 Fertilizer (NPK) recommendations

🤖 Conversational advisory

🛒 Agri-commerce integration

🧠 Machine Learning Architecture
Hybrid Yield Prediction Stack

Our prediction engine uses a bias-controlled hybrid modeling framework:

XGBoost → District-level historical yield pattern learning

ARIMAX–LSTM → Season-synced temporal modeling with exogenous variables

Ridge Regression → Regularization & bias stabilization

Data Inputs

30+ years district yield records

Historical weather & soil moisture

Rolling NDVI (Oceansat-2 / Bhuvan)

NASA-POWER daily climate layers

Local irrigation data

All models are crop-season synchronized to eliminate look-ahead bias.

💧 Smart Irrigation Engine (7-Day Plan)

The irrigation module combines:

FAO-56 evapotranspiration equations (pyfao56)

Crop-stage specific Kc curves

Forecast-based ETo correction

Random Forest residual model

Real-time soil moisture calibration

Output:

Daily water requirement (mm / liters per acre)

Pump runtime estimation

7-day forward irrigation schedule

This ensures adaptive, climate-aware irrigation planning.

🤖 Conversational AI Interface

The chatbot serves as the farmer-facing interface.

Structured Chatflow

Collects validated inputs:

District

Crop

Plot size

Date sown

Architecture

User inputs collected via guided flow

Backend validates and formats data

ML inference generates predictions

LLM formats response into practical advisory

The LLM is used only for explanation — never for prediction.

🌾 IoT Hardware Integration
Hardware Stack

DHT11 (temperature & humidity)

Soil moisture sensor

Arduino (sensor controller & data transmission)

Flow

Sensors → Arduino → Backend API → Irrigation Engine → 7-Day Plan → Farmer / Pump advisory

This bridges real-time field data with predictive intelligence.

🛒 Integrated Agri-Commerce Platform

Role-based marketplace with authentication.

Authentication

Sign Up / Login

Role-based access (Buyer / Seller)

Buyer Dashboard

View listed products

Real-time stock updates

Add to cart

Mock payment checkout

Dynamic inventory update

Seller Dashboard

Add / edit products

Set price & quantity

Manage inventory

Auto-publish to buyer dashboard

This creates a closed-loop ecosystem for agricultural input distribution.

🧱 Tech Stack
Frontend

HTML, CSS, JavaScript

Backend

Node.js / Express

ML & Data Science

Python

XGBoost

ARIMAX–LSTM

Ridge Regression

Random Forest

pyfao56

APIs & Data

NASA-POWER Weather Data

NDVI Satellite Layers

Gemini API (response formatting)

Hardware

Arduino

Soil & Climate Sensors

🌍 Impact

AgriAI enables:

Data-driven farming

Reduced water wastage

Optimized fertilizer usage

Yield stability

Increased income predictability

It shifts agriculture from reactive decision-making to predictive intelligence.

🚀 Future Scope

Full pump automation

Mobile application deployment

Expanded regional language support

Real payment gateway integration

Expanded crop database

Made with the vision of building a scalable AI-driven agricultural ecosystem.

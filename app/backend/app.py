from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import os

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load data
try:
    rankings_df = pd.read_csv("rankings.csv")
    features_df = pd.read_csv("gene_features.csv")
except FileNotFoundError as e:
    print(f"Warning: {e}")
    rankings_df = pd.DataFrame()
    features_df = pd.DataFrame()

@app.get("/")
async def read_root():
    return {"status": "EpiRank Backend is Running", "total_genes": len(rankings_df)}

@app.get("/api/rankings")
async def get_rankings():
    """Returns the full list of ranked genes"""
    return rankings_df.to_dict(orient="records")

@app.get("/api/metrics")
async def get_all_metrics():
    """Returns detailed features for all genes"""
    return features_df.to_dict(orient="records")

@app.get("/api/explain/{gene_name}")
async def explain_gene(gene_name: str):
    """Returns details for a specific gene"""
    gene_data = features_df[features_df['gene'] == gene_name.upper()]
    if gene_data.empty:
        return {"error": "Gene not found"}
    return gene_data.iloc[0].to_dict()

@app.get("/api/stats")
async def get_stats():
    """Returns real summary statistics for the dashboard"""
    if rankings_df.empty:
        return {
            "total_genes": 0,
            "avg_score": 0,
            "top_gene": "N/A"
        }
    
    return {
        "total_genes": len(rankings_df),
        "avg_score": float(rankings_df['score'].mean()) if 'score' in rankings_df.columns else 0,
        "top_gene": rankings_df.iloc[0]['gene'] if 'gene' in rankings_df.columns else "N/A"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
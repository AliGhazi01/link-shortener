from fastapi import FastAPI, HTTPException, status
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
import secrets

app = FastAPI(title = "url-shortener API")

mock_db = {}

class URLShortenRequest(BaseModel):
    long_url: HttpUrl

@app.post("/shorten", status_code=status.HTTP_201_CREATED)
def shorten_url(request: URLShortenRequest):
    # Convert the Pydantic HttpUrl object into a standard string
    url_str = str(request.long_url)
    
    # Generate a random, unique 6-character string for the short ID
    short_id = secrets.token_urlsafe(4)[:6]
    
    # Save it to our temporary dictionary database
    mock_db[short_id] = url_str
    
    # Return the short ID and the full redirect URL to the user
    return {
        "short_id": short_id,
        "short_url": f"http://localhost:8000/{short_id}",
        "original_url": url_str
    }

# 4. Endpoint 2: Redirect users from the short URL to the original URL
@app.get("/{short_id}")
def redirect_to_url(short_id: str):
    # Check if the short ID exists in our dictionary
    if short_id not in mock_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Short URL not found or has expired"
        )
    
    # Fetch the original URL and redirect the user (HTTP 307 Temporary Redirect)
    original_url = mock_db[short_id]
    return RedirectResponse(url=original_url)
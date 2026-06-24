import os
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

def create_session_with_retries():
    session = requests.Session()
    
    # Configure retries: 5 attempts, backing off exponentially (1s, 2s, 4s, 8s...)
    # It will retry on common server errors (500, 502, 503, 504) and connection timeouts
    retries = Retry(
        total=5,
        backoff_factor=1,
        status_forcelist=[500, 502, 503, 504],
        raise_on_status=False
    )
    
    # Apply the retry strategy to both HTTP and HTTPS protocols
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    # Set a realistic browser User-Agent to prevent aggressive rate-limiting
    session.headers.update({
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    })
    
    return session

def fetch_scheme_nav(scheme_code, session, output_dir="data/raw"):
    url = f"https://api.mfapi.in/mf/{scheme_code}"
    print(f"Fetching NAV history for scheme: {scheme_code}...")
    
    try:
        # Increase timeout slightly to 15 seconds to allow for slow handshakes
        response = session.get(url, timeout=15)
        response.raise_for_status()
        
        data = response.json()
        
        # Verify if the API returned actual data
        if "data" in data and len(data["data"]) > 0:
            import pandas as pd
            
            # Extract metadata and history
            meta = data["meta"]
            nav_list = data["data"]
            
            # Convert to DataFrame
            df = pd.DataFrame(nav_list)
            df["scheme_code"] = meta.get("scheme_code")
            df["scheme_name"] = meta.get("scheme_name")
            
            # Ensure target directory exists
            os.makedirs(output_dir, exist_ok=True)
            
            # Save raw data as CSV
            output_file = os.path.join(output_dir, f"nav_{scheme_code}.csv")
            df.to_csv(output_file, index=False)
            print(f"Successfully saved data to {output_file} ({len(df)} rows)")
            return True
        else:
            print(f"Warning: No data found in response for scheme {scheme_code}")
            return False
            
    except requests.exceptions.Timeout:
        print(f"Error: Connection timed out for scheme {scheme_code} after multiple retries.")
    except requests.exceptions.RequestException as e:
        print(f"Network error occurred for scheme {scheme_code}: {e}")
    return False

if __name__ == "__main__":
    # Scheme list from your Day 1 objectives
    schemes = {
        "125497": "HDFC Top 100 Direct",
        "119551": "SBI Bluechip",
        "120503": "ICICI Bluechip",
        "118632": "Nippon Large Cap",
        "119092": "Axis Bluechip",
        "120841": "Kotak Bluechip"
    }
    
    session = create_session_with_retries()
    
    for code, name in schemes.items():
        print(f"\nProcessing: {name} ({code})")
        fetch_scheme_nav(code, session)
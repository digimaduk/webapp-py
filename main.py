# def main():
#     print("Hello from webapp-py!")
#
#
# if __name__ == "__main__":
#     main()

from fastapi import FastAPI
import uvicorn
import httpx

app = FastAPI()
GRAPHQL_API_URL = "https://countries.trevorblades.com/"

@app.get("/")
def read_root():
    return {"message": "Hello from inside a script!"}

@app.get("/countries")
async def call_graphql():
    query = """
    query {
        countries {
            code
            name
        }
    }
    """
    response = httpx.post(GRAPHQL_API_URL, json={"query": query})
    data = response.json()
    return data

@app.get("/country/{code}")
async def get_country(code: str):
    query = """
    query getCountry($code: ID!) {
      country(code: $code) {
        name
        native
        capital
        emoji
        currency
        languages {
          code
          name
        }
      }
    }
    """
    variables = {"code": code.upper()}
    async with httpx.AsyncClient() as client:
        response = await client.post(GRAPHQL_API_URL, json={"query": query, "variables": variables})
        response.raise_for_status()
        return response.json()

# Only run the server if this file is executed directly
if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)

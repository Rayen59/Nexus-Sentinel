import os
import subprocess
import time

class NetworkManager:
    def __init__(self, port=8080):
        self.port = port

    def start_server(self, directory="web_pages"):
        if not os.path.exists(directory): os.makedirs(directory)
        print(f"[*] Server started on 127.0.0.1:{self.port}")
        # Lance PHP en arrière-plan
        os.system(f"php -S 127.0.0.1:{self.port} -t {directory} > /dev/null 2>&1 &")

    def start_tunnel(self):
        print("[*] Generating Public Link... Please wait.")
        # Lance cloudflared et crée un log temporaire pour lire l'URL
        os.system(f"cloudflared tunnel --url http://127.0.0.1:{self.port} > tunnel.log 2>&1 &")
        
        time.sleep(8) # On attend que le lien soit généré
        
        # Cherche l'URL dans le fichier log
        if os.path.exists("tunnel.log"):
            with open("tunnel.log", "r") as f:
                log = f.read()
                if "trycloudflare.com" in log:
                    # On extrait le lien
                    for line in log.split("\n"):
                        if "trycloudflare.com" in line:
                            url = line.split("|")[0].strip().split(" ")[-1]
                            print(f"\033[92m\n[+] GLOBAL LINK: {url}\033[0m")
                            print("[!] Send this link to the target.")
                else:
                    print("[-] Error: Link not found. Check your internet.")


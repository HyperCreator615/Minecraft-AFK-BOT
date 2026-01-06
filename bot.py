import lodestone
from flask import Flask
from threading import Thread
import time

# --- 1. THE WEB SERVER (To keep Render awake) ---
app = Flask('')

@app.route('/')
def home():
    return "Cracked Bot is Online!"

def run_web_server():
    app.run(host='0.0.0.0', port=10000)

def keep_alive():
    t = Thread(target=run_web_server)
    t.start()

# --- 2. THE MINECRAFT BOT ---
def start_minecraft_bot():
    bot = lodestone.createBot(
        host='YOUR_SERVER_IP',   # Example: 'my-cracked-server.net'
        port=25565,
        username='AFK_Bot_Pro',  # Use any name you want
        version='1.20.1',        # Change to match your server version
        auth='offline'           # THIS IS FOR CRACKED SERVERS
    )

    @bot.on('spawn')
    def handle_spawn(*args):
        print("Bot joined the cracked server!")
        
        # Simple Anti-AFK Loop
        while True:
            bot.setControlState('jump', True)
            time.sleep(0.5)
            bot.setControlState('jump', False)
            time.sleep(60) # Jump every 60 seconds

# --- 3. RUN EVERYTHING ---
if __name__ == "__main__":
    keep_alive()           
    start_minecraft_bot()

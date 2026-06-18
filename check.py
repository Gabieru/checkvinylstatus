import requests
from bs4 import BeautifulSoup
import time
import json
import webbrowser
import sys
import io
import random
import winsound
from plyer import notification
import os
from dotenv import load_dotenv

load_dotenv()

if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

TOKEN = os.getenv("TOKEN")
URL_TEST = os.getenv("URL_TEST")
URL_OBJETIVO = os.getenv("URL_OBJETIVO")
INTERVALO = 40 

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "es-CL,es;q=0.9,en;q=0.8",
    "Referer": "https://www.google.com/"
}

def obtener_usuarios():
    url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
    ids = set()
    try:
        res = requests.get(url, timeout=10).json()
        if res.get("ok"):
            for update in res.get("result", []):
                if "message" in update:
                    ids.add(update["message"]["chat"]["id"])
                elif "my_chat_member" in update:
                    ids.add(update["my_chat_member"]["chat"]["id"])
                elif "callback_query" in update:
                    ids.add(update["callback_query"]["message"]["chat"]["id"])
        return list(ids)
    except:
        return []

def enviar_telegram(mensaje):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    lista_usuarios = obtener_usuarios()
    for chat_id in lista_usuarios:
        payload = {"chat_id": chat_id, "text": mensaje, "parse_mode": "HTML"}
        try:
            requests.post(url, data=payload, timeout=10)
        except:
            pass

def hay_disponibilidad(html):
    soup = BeautifulSoup(html, 'html.parser')
    if '"availability":"https://schema.org/InStock"' in html or 'InStock' in html:
        return True, "Deteccion por JSON-LD / Texto Interno"
    stock_p = soup.find("p", class_="stock")
    if stock_p:
        clases = stock_p.get('class', [])
        if "in-stock" in clases or "Disponible" in stock_p.get_text():
            return True, "Deteccion por Clase CSS / Texto"
    if soup.find("button", class_="single_add_to_cart_button") or soup.find("input", {"name": "add-to-cart"}):
        return True, "Deteccion por Boton de Compra"
    return False, "Sigue agotado"

def alerta_total(motivo):
    hora = time.strftime('%H:%M:%S')
    print(f"\n[{hora}] STOCK ENCONTRADO -> {motivo}")
    enviar_telegram(f"ALERTA: STOCK DETECTADO\n\nVinilo: Candelabro\n\nLink: {URL_OBJETIVO}")

    webbrowser.open(URL_OBJETIVO)
    winsound.Beep(300, 600)
    time.sleep(0.2)

print("Monitor Local iniciado")

while True:
    try:
        url_fresca = f"{URL_OBJETIVO}?v={random.randint(1, 999999)}"
        res = requests.get(url_fresca, headers=HEADERS, timeout=15)
        if res.status_code == 200:
            stock, mensaje = hay_disponibilidad(res.text)
            if stock:
                alerta_total(mensaje)
                break
            else:
                print(f"[{time.strftime('%H:%M:%S')}] {mensaje}", end='\r')
        elif res.status_code == 403:
            time.sleep(120)
    except:
        time.sleep(10)
    time.sleep(INTERVALO)
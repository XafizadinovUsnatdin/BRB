from playwright.sync_api import sync_playwright
import json
import requests
import time
from datetime import datetime

# ================== CONFIG ==================
BASE_URL = "https://xt-xarid.uz"
API_RPC = "https://api.xt-xarid.uz/rpc"
API_URPC = "https://api.xt-xarid.uz/urpc"

headers = {
    "Content-Type": "application/json",
    "x-dbrpc-language": "uz_UZ@cyrillic",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

session = requests.Session()

def rpc_call(method, params, is_urpc=False):
    url = API_URPC if is_urpc else API_RPC
    payload = {
        "id": 1,
        "jsonrpc": "2.0",
        "method": method,
        "params": params
    }
    resp = session.post(url, json=payload, headers=headers)
    if resp.status_code == 200:
        return resp.json().get("result")
    else:
        print(f"Error {resp.status_code}: {resp.text}")
        return None
    
def get_procedure(proc_id):
    """Bitta tender/procedure haqida to'liq ma'lumot"""
    return rpc_call("get_proc", {"proc_id": proc_id}, is_urpc=True)

def get_lots(proc_id):
    return rpc_call("get_lots", {"proc_id": proc_id}, is_urpc=True)

def get_items(proc_id, lot_id, limit=100):
    """Eng muhimi — mahsulot parametrlari shu yerda"""
    return rpc_call("get_items", {
        "proc_id": proc_id,
        "lot_id": lot_id,
        "limit": limit,
        "offset": 0
    }, is_urpc=True)

# ================== MISOL: Bir nechta procedurani scrap qilish ==================
def scrape_procedures(proc_ids):
    for proc_id in proc_ids:
        print(f"\n=== Scraping Procedure {proc_id} ===")
        
        proc = get_procedure(proc_id)
        lots = get_lots(proc_id)
        
        if lots and "lots" in lots:
            for lot in lots["lots"]:
                lot_id = lot["id"]
                items = get_items(proc_id, lot_id)
                
                if items:
                    for item in items:
                        product_props = item.get("fields", {}).get("product_properties", {})
                        print(f"Item {item.get('item_id')} - Properties: {product_props}")
                        
                        # Bu yerni DB ga saqlash kerak
                        save_to_db(proc_id, lot_id, item, product_props)
        
        time.sleep(1)  # Rate limit
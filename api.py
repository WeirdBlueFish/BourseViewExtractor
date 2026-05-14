from concurrent.futures import ThreadPoolExecutor, as_completed
import pandas as pd
from utils import *
import requests
import time
import os

COOKIE = "PASTE_COOKIE_HERE"


base_url = "https://www.bourseview.com/api/v2/exchanges/IRTSENO/stocks"

headers = {
    "Accept": "*/*",
    "Accept-Language": "fa-IR,fa;q=0.9",
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://www.bourseview.com/",
    "X-Language": "FA",
    "Cookie": COOKIE
}

params = {
    "asReported": "false",
    "scenario": "actual",
    "revise": "",
    "view": "origin,vertical",
    "consolidated": "false",
    "timeFrame": "yearly",
    "lastN": "11"
}

# =========================
# FINANCIAL RATIOS
# =========================

def get_financial_stats(index_code):

    url = f"https://www.bourseview.com/api/v2/exchanges/IREX/indices/{index_code}/financialStats"

    params = {
        "lastN": "51",
        "timeFrame": "quarterly"
    }

    r = requests.get(url, headers=headers, params=params)

    data = r.json()

    rows = []

    for item in data["items"]:

        ratio_name = item["name"]

        for v in item["items"]:

            rows.append({
                "ratio": ratio_name,
                "period": v["periodEndingDate"],
                "value": v["value"]
            })

    df = pd.DataFrame(rows)
    if df.empty or "value" not in df.columns:
        return pd.DataFrame()
    
    table = df.pivot_table(
        index="ratio",
        columns="period",
        values="value",
        aggfunc="first"
    ).reset_index()

    return table


# =========================
# PRODUCTIONS
# =========================

def get_productions(stock_id):

    url = f"{base_url}/{stock_id}/productions"

    params = {
        "asReported": "false",
        "scenario": "actual",
        "view": "origin,vertical,growthrate",
        "exportDomestic": "false",
        "timeFrame": "yearly",
        "reportHistory": "true",
        "lastN": "11"
    }

    r = requests.get(url, headers=headers, params=params)

    data = r.json()

    rows = []

    for period in data["items"]:

        period_date = to_shamsi(period["periodEndingDate"])

        for p in period["productionItems"]:

            row_name = f'{p["productionItemName"]} - {p["productName"]}'

            rows.append({
                "item": row_name,
                "period": period_date,
                "value": p.get("valueOrigin")
            })

    df = pd.DataFrame(rows)
    if df.empty or "value" not in df.columns:
        return pd.DataFrame()
    
    table = df.pivot_table(
        index="item",
        columns="period",
        values="value",
        aggfunc="first"
    ).reset_index()

    return table


# =========================
# INVENTORY TURNOVER
# =========================

def get_inventory_turnover(stock_id):

    url = f"{base_url}/{stock_id}/inventoryTurnover"

    params = {
        "asReported": "false",
        "scenario": "actual,budget",
        "view": "origin,vertical,growthrate",
        "exportDomestic": "false",
        "timeFrame": "yearly",
        "lastN": "11"
    }

    r = requests.get(url, headers=headers, params=params)

    data = r.json()

    rows = []

    for section_name, periods in data["items"].items():

        for period in periods:

            period_date = to_shamsi(period["periodEndingDate"])

            for p in period["productionItems"]:

                row_name = f'{p["productionItemName"]} - {p["productName"]}'

                rows.append({
                    "item": row_name,
                    "period": period_date,
                    "value": p.get("valueOrigin")
                })

    df = pd.DataFrame(rows)
    if df.empty or "value" not in df.columns:
        return pd.DataFrame()

    table = df.pivot_table(
        index="item",
        columns="period",
        values="value",
        aggfunc="first"
    ).reset_index()

    return table


# =========================
# ADMIN EXPENSES
# =========================

def get_corporate_admin_expenses(stock_id):

    url = f"{base_url}/{stock_id}/corporateAdministrativeExpenses"

    params = {
        "asReported": "false",
        "scenario": "actual",
        "view": "origin,vertical,growthrate",
        "exportDomestic": "false",
        "timeFrame": "yearly",
        "lastN": "10"
    }

    r = requests.get(url, headers=headers, params=params)

    data = r.json()

    rows = []

    for section_name, periods in data["items"].items():

        for period in periods:

            period_date = to_shamsi(period["periodEndingDate"])

            for p in period["productionItems"]:

                rows.append({
                    "item": p["productName"],
                    "period": period_date,
                    "value": p.get("valueOrigin")
                })

    df = pd.DataFrame(rows)
    if df.empty or "value" not in df.columns:
        return pd.DataFrame()
    
    table = df.pivot_table(
        index="item",
        columns="period",
        values="value",
        aggfunc="first"
    ).reset_index()

    return table


# =========================
# OTHER REVENUE
# =========================

def get_other_revenue(stock_id):

    url = f"{base_url}/{stock_id}/otherRevenue"

    params = {
        "asReported": "false",
        "scenario": "actual",
        "view": "origin,vertical,growthrate",
        "exportDomestic": "false",
        "timeFrame": "yearly",
        "lastN": "10"
    }

    r = requests.get(url, headers=headers, params=params)

    data = r.json()

    rows = []

    for section_name, periods in data["items"].items():

        for period in periods:

            period_date = to_shamsi(period["periodEndingDate"])

            for p in period["productionItems"]:

                rows.append({
                    "item": p["productName"],
                    "period": period_date,
                    "value": p.get("valueOrigin")
                })

    df = pd.DataFrame(rows)
    if df.empty or "value" not in df.columns:
        return pd.DataFrame()
    
    table = df.pivot_table(
        index="item",
        columns="period",
        values="value",
        aggfunc="first"
    ).reset_index()

    return table


# =========================
# FX & LOANS
# =========================

def get_fx_loans(stock_id):

    url = f"{base_url}/{stock_id}/fxAndLoans"

    params = {
        "asReported": "false",
        "scenario": "actual,budget",
        "view": "origin,vertical,growthrate",
        "exportDomestic": "false",
        "timeFrame": "yearly",
        "lastN": "11"
    }

    r = requests.get(url, headers=headers, params=params)

    data = r.json()

    rows = []

    for section_name, periods in data["items"].items():

        for period in periods:

            period_date = to_shamsi(period["periodEndingDate"])

            for p in period["productionItems"]:

                rows.append({
                    "type": p["productionItemName"],
                    "product": p["productName"],
                    "unit": p["unitName"],
                    "period": period_date,
                    "value": p.get("valueOrigin")
                })

    df = pd.DataFrame(rows)

    if df.empty or "type" not in df.columns:
        return pd.DataFrame()

    df["item"] = (
        df["type"].astype(str)
        + " | " +
        df["product"].astype(str)
        + " | " +
        df["unit"].astype(str)
    )

    table = df.pivot_table(
        index="item",
        columns="period",
        values="value",
        aggfunc="first"
    ).reset_index()

    return table


# =========================
# FINANCIAL STATEMENTS
# =========================

def get_statement(stock_id, statement_type):

    url = f"{base_url}/{stock_id}/{statement_type}"

    r = requests.get(url, headers=headers, params=params)

    data = r.json()

    rows = []

    for period in data["items"]:

        date = to_shamsi(period["periodEndingDate"])

        for item in period["statementItems"]:

            rows.append({
                "title": item["statementItemName"],
                "order": item["displayOrder"],
                "period": date,
                "value": item["value"]
            })

    df = pd.DataFrame(rows)
    if df.empty or "value" not in df.columns:
        return pd.DataFrame()

    table = df.pivot_table(
        index=["order", "title"],
        columns="period",
        values="value",
        aggfunc="first"
    ).reset_index()

    table = table.sort_values("order")
    table = table.drop(columns=["order"])

    return table

# =========================
# SAFE CALL
# =========================

def safe_call(name, func, *args):

    try:
        df = func(*args)

        if df is None or df.empty:
            return name, None

        return name, df

    except Exception as e:
        print(f"{name} error:", e)
        return name, None
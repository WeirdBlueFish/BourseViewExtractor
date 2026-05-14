from api import *
from utils import *

mapping = pd.read_excel("stock_mapping.xlsx")

os.makedirs("companies", exist_ok=True)

for _, row in mapping.iterrows():

    ticker = row["ticker"]
    index_code = row["index_code"]
    file_name = row["symbol"]

    if pd.isna(ticker):
        print(f"skip {file_name} (no ticker)")
        continue

    output_file = f"companies/{file_name}.xlsx"

    if os.path.exists(output_file):
        print(f"skip {file_name} (already exists)")
        continue

    print(f"Processing {file_name} ...")

    tasks = {
        "BalanceSheet": (
            get_statement,
            ticker,
            "balanceSheets"
        ),

        "IncomeStatement": (
            get_statement,
            ticker,
            "incomeStatements"
        ),

        "CashFlow": (
            get_statement,
            ticker,
            "cashFlows"
        ),

        "FinancialRatios": (
            get_financial_stats,
            index_code
        ),

        "Production": (
            get_productions,
            ticker
        ),

        "InventoryTurnover": (
            get_inventory_turnover,
            ticker
        ),

        "AdminExpenses": (
            get_corporate_admin_expenses,
            ticker
        ),

        "OtherRevenue": (
            get_other_revenue,
            ticker
        ),

        "FXLoans": (
            get_fx_loans,
            ticker
        ),
    }

    with pd.ExcelWriter(output_file) as writer:

        with ThreadPoolExecutor(max_workers=4) as executor:

            futures = []

            for sheet_name, task in tasks.items():

                func = task[0]
                args = task[1:]

                future = executor.submit(
                    safe_call,
                    sheet_name,
                    func,
                    *args
                )

                futures.append(future)

            for future in as_completed(futures):

                sheet_name, df = future.result()

                if df is not None and not df.empty:

                    try:
                        df.to_excel(
                            writer,
                            sheet_name=sheet_name,
                            index=False
                        )

                    except Exception as e:
                        print(f"excel write error ({sheet_name}):", e)

    print(f"{file_name}.xlsx created")

    time.sleep(1)
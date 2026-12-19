"""Bills of exchange, financial statements, ratios and cash-flow calculators."""
from emit import C, m, n, p, s, t, D, mo, nu, pc, ra, dt, emit

# ---------------- F. Bills of Exchange ----------------
CAT = "Bills of Exchange"
C("due_date", "Bill Due Date", CAT, "Maturity date including days of grace.",
  "due date bill maturity grace", [D("bill_date", "Bill date", "20260101"), n("term", "Term (days after date)", "90"),
                                   n("grace", "Days of grace", "3")],
  [dt("Due date", "dateadd(bill_date,term+grace)")],
  "Due date = Bill date + Term + Days of grace",
  note="Under many negotiable-instrument laws, three days of grace are added; check the applicable rule.")
C("days_of_grace", "Days of Grace", CAT, "Maturity date under different grace conventions.",
  "grace days convention", [D("bill_date", "Bill date / date of sight", "20260101"), n("term", "Term (days)", "60"),
                            s("convention", "Convention", ["3 days of grace|3", "No grace (0 days)|0", "30 December rule|3"])],
  [nu("Days of grace", "convention"), dt("Maturity date", "dateadd(bill_date,term+convention)")],
  "Maturity = Bill date + Term + Grace days")
C("maturity_date", "Maturity Date", CAT, "Maturity date for a usance bill.",
  "maturity date bill", [D("bill_date", "Date of bill", "20260315"), n("months", "Term (months)", "3"),
                         n("grace", "Days of grace", "3")],
  [dt("Maturity date (approx.)", "dateadd(bill_date,months*30+grace)")],
  "Maturity ≈ Bill date + Months × 30 + Grace days",
  note="Calendar-month maturity should be verified against the instrument's stated due date.")
C("bank_discount", "Bank Discount", CAT, "Discount charged by a bank for discounting a bill.",
  "bank discount bill", [m("amount", "Bill amount", "100000"), p("rate", "Discount rate % p.a.", "12"), n("days", "Unexpired days", "60")],
  [mo("Bank discount", "amount*rate/100*days/365"), mo("Net proceeds", "amount-amount*rate/100*days/365")],
  "Discount = Bill amount × Rate × Days ÷ 36500")
C("discounting_of_bill", "Discounting of Bill", CAT, "Proceeds from discounting a bill of exchange.",
  "discounting bill proceeds", [m("amount", "Bill amount", "100000"), p("rate", "Discount rate %", "10"),
                                n("days", "Days to maturity", "90"), m("charges", "Other charges", "500")],
  [mo("Discount", "amount*rate/100*days/365"), mo("Net proceeds", "amount-amount*rate/100*days/365-charges")],
  "Net proceeds = Bill amount − Discount − Charges")
C("rebate_on_bill", "Rebate on Bill", CAT, "Rebate for early retirement of a bill.",
  "rebate bill early", [m("amount", "Bill amount", "100000"), p("rate", "Rebate rate % p.a.", "10"), n("days", "Unexpired days", "45")],
  [mo("Rebate", "amount*rate/100*days/365"), mo("Amount paid", "amount-amount*rate/100*days/365")],
  "Rebate = Bill amount × Rate × Unexpired days ÷ 36500")
C("noting_charges", "Noting Charges", CAT, "Total claim when a bill is dishonoured.",
  "noting charges dishonour", [m("bill", "Bill amount", "100000"), m("charges", "Noting charges", "500")],
  [mo("Total amount due", "bill+charges")], "Total = Bill amount + Noting charges")
C("renewal_of_bill", "Renewal of Bill", CAT, "New bill amount after part payment and interest.",
  "renewal bill interest part payment", [m("old", "Old bill amount", "100000"), m("paid", "Part payment", "40000"),
                                         p("rate", "Interest % p.a.", "12"), n("months", "New period (months)", "3")],
  [mo("Interest on unpaid amount", "(old-paid)*rate/100*months/12"),
   mo("New bill amount", "old-paid+(old-paid)*rate/100*months/12")],
  "New bill = Old bill − Part payment + Interest on balance")
C("interest_renewed_bill", "Interest on Renewed Bill", CAT, "Interest on the balance under renewal.",
  "interest renewal bill", [m("balance", "Unpaid balance", "60000"), p("rate", "Interest % p.a.", "12"), n("months", "Months", "3")],
  [mo("Interest", "balance*rate/100*months/12")], "Interest = Balance × Rate × Months ÷ 1200")
C("dishonour_amount", "Dishonour Amount", CAT, "Amount recoverable on dishonour of a bill.",
  "dishonour bill amount", [m("bill", "Bill amount", "100000"), m("noting", "Noting charges", "500"),
                            p("interest", "Interest % p.a.", "10"), n("months", "Months from dishonour", "2")],
  [mo("Interest", "(bill+noting)*interest/100*months/12"), mo("Total claim", "bill+noting+(bill+noting)*interest/100*months/12")],
  "Total = Bill + Noting charges + Interest")
C("endorsement", "Endorsement of Bill", CAT, "Value realised by endorsing a bill.",
  "endorsement bill discount", [m("bill", "Bill amount", "100000"), p("discount", "Endorsement discount %", "2")],
  [mo("Endorsed value", "bill*(1-discount/100)")], "Value = Bill amount × (1 − Discount %)")
C("retirement_of_bill", "Retirement of Bill", CAT, "Amount paid to retire a bill before maturity.",
  "retirement bill rebate", [m("bill", "Bill amount", "100000"), p("rebate", "Rebate % p.a.", "10"), n("days", "Unexpired days", "30")],
  [mo("Rebate", "bill*rebate/100*days/365"), mo("Amount paid", "bill-bill*rebate/100*days/365")],
  "Amount paid = Bill − Rebate")

# ---------------- G. Financial Statements ----------------
CAT = "Financial Statements"
C("net_sales", "Net Sales", CAT, "Sales less sales returns.", "net sales revenue returns",
  [m("sales", "Gross sales", "1000000"), m("returns", "Sales returns", "20000")],
  [mo("Net sales", "sales-returns")], "Net sales = Gross sales − Sales returns", home=True)
C("net_purchases", "Net Purchases", CAT, "Purchases less purchase returns.", "net purchases returns",
  [m("purchases", "Gross purchases", "600000"), m("returns", "Purchase returns", "15000")],
  [mo("Net purchases", "purchases-returns")], "Net purchases = Purchases − Purchase returns")
C("opening_inventory", "Opening Inventory", CAT, "Opening stock carried from the previous year.",
  "opening inventory stock", [m("previous_closing", "Previous year closing inventory", "150000")],
  [mo("Opening inventory", "previous_closing")], "Opening inventory = Previous year's closing inventory")
C("closing_inventory", "Closing Inventory", CAT, "Closing stock implied by cost of goods sold.",
  "closing inventory stock cogs", [m("opening", "Opening inventory", "150000"), m("purchases", "Purchases", "600000"),
                                   m("sales", "Sales", "1000000"), p("gp_rate", "Gross profit rate %", "25")],
  [mo("Cost of goods sold", "sales*(1-gp_rate/100)"), mo("Goods available", "opening+purchases"),
   mo("Closing inventory", "opening+purchases-sales*(1-gp_rate/100)")],
  "Closing = Opening + Purchases − COGS")
C("gross_profit", "Gross Profit", CAT, "Net sales less cost of goods sold.", "gross profit gp trading",
  [m("sales", "Net sales", "1000000"), m("cogs", "Cost of goods sold", "700000")],
  [mo("Gross profit", "sales-cogs"), pc("Gross profit %", "(sales-cogs)/sales*100")],
  "Gross profit = Net sales − COGS", home=True)
C("gross_loss", "Gross Loss", CAT, "Cost of goods sold in excess of net sales.", "gross loss trading",
  [m("cogs", "Cost of goods sold", "800000"), m("sales", "Net sales", "700000")],
  [mo("Gross loss", "max(0,cogs-sales)")], "Gross loss = COGS − Net sales (if positive)")
C("cost_of_goods_sold", "Cost of Goods Sold", CAT, "COGS from opening stock, purchases and closing stock.",
  "cogs cost goods sold", [m("opening", "Opening inventory", "150000"), m("purchases", "Net purchases", "600000"),
                           m("direct", "Direct expenses", "50000"), m("closing", "Closing inventory", "100000")],
  [mo("COGS", "opening+purchases+direct-closing")], "COGS = Opening + Purchases + Direct expenses − Closing", home=True)
C("direct_expenses", "Direct Expenses", CAT, "Sum of direct expenses for a trading account.",
  "direct expenses", [m("a", "Wages", "50000"), m("b", "Freight inward", "20000"), m("c", "Other direct", "10000")],
  [mo("Total direct expenses", "sum(a,b,c)")], "Total = Sum of direct expenses")
C("operating_expenses", "Operating Expenses", CAT, "Sum of indirect operating expenses.",
  "operating expenses opex", [m("a", "Salaries", "200000"), m("b", "Rent", "120000"),
                              m("c", "Administrative", "80000"), m("d", "Selling & distribution", "60000")],
  [mo("Total operating expenses", "sum(a,b,c,d)")], "Total = Sum of operating expenses")
C("non_operating_expenses", "Non-Operating Expenses", CAT, "Finance and other non-operating expenses.",
  "non operating expenses", [m("interest", "Interest paid", "50000"), m("loss", "Loss on sale of asset", "10000"),
                             m("other", "Other", "0")],
  [mo("Total", "sum(interest,loss,other)")], "Total = Sum of non-operating expenses")
C("operating_income", "Operating Income", CAT, "Gross profit less operating expenses.", "operating profit",
  [m("gp", "Gross profit", "300000"), m("opex", "Operating expenses", "200000")],
  [mo("Operating income", "gp-opex")], "Operating income = Gross profit − Operating expenses")
C("net_profit", "Net Profit", CAT, "Net profit after all expenses and tax.", "net profit pat bottom line",
  [m("gp", "Gross profit", "300000"), m("opex", "Operating expenses", "150000"), m("other_income", "Other income", "20000"),
   m("non_op", "Non-operating expenses", "50000"), m("tax", "Tax provision", "25000")],
  [mo("Net profit", "gp-opex+other_income-non_op-tax"), pc("Net profit % on GP", "(gp-opex+other_income-non_op-tax)/gp*100")],
  "Net profit = GP − Operating expenses + Other income − Non-operating expenses − Tax")
C("net_loss", "Net Loss", CAT, "Loss when expenses exceed income.", "net loss",
  [m("income", "Total income", "300000"), m("expenses", "Total expenses", "350000")],
  [mo("Net loss", "max(0,expenses-income)")], "Net loss = Expenses − Income (if positive)")
C("adjusted_profit", "Adjusted Profit", CAT, "Profit after removing non-recurring items.",
  "adjusted profit例外", [m("net", "Net profit", "500000"), m("non_recurring_gain", "Non-recurring gain", "50000"),
                          m("non_recurring_loss", "Non-recurring loss", "20000")],
  [mo("Adjusted profit", "net-non_recurring_gain+non_recurring_loss")],
  "Adjusted profit = Net profit − Non-recurring gains + Non-recurring losses")
C("total_assets", "Total Assets", CAT, "Current and non-current assets combined.", "total assets balance sheet",
  [m("current", "Current assets", "500000"), m("noncurrent", "Non-current assets", "1000000")],
  [mo("Total assets", "current+noncurrent")], "Total assets = Current + Non-current assets")
C("current_assets", "Current Assets", CAT, "Sum of current assets.", "current assets",
  [m("cash", "Cash & bank", "100000"), m("debtors", "Trade receivables", "200000"),
   m("inventory", "Inventory", "150000"), m("prepaid", "Prepaid expenses", "20000")],
  [mo("Total current assets", "sum(cash,debtors,inventory,prepaid)")], "Total = Cash + Receivables + Inventory + Prepaid")
C("non_current_assets", "Non-Current Assets", CAT, "Sum of fixed and long-term assets.", "non current assets fixed",
  [m("ppe", "Property, plant & equipment", "800000"), m("intangibles", "Intangible assets", "100000"),
   m("investments", "Long-term investments", "200000")],
  [mo("Total non-current assets", "sum(ppe,intangibles,investments)")], "Total = PPE + Intangibles + Long-term investments")
C("current_liabilities", "Current Liabilities", CAT, "Sum of short-term obligations.", "current liabilities",
  [m("creditors", "Trade payables", "180000"), m("outstanding", "Outstanding expenses", "30000"),
   m("short_loan", "Short-term borrowings", "50000")],
  [mo("Total current liabilities", "sum(creditors,outstanding,short_loan)")], "Total = Payables + Outstanding + Short-term debt")
C("non_current_liabilities", "Non-Current Liabilities", CAT, "Sum of long-term obligations.", "non current liabilities",
  [m("term_loan", "Term loan", "600000"), m("debentures", "Debentures", "300000"), m("other", "Other long-term", "50000")],
  [mo("Total non-current liabilities", "sum(term_loan,debentures,other)")], "Total = Long-term debt + Debentures + Others")
C("owners_equity", "Owner's Equity", CAT, "Capital less drawings plus retained profit.", "owners equity capital",
  [m("capital", "Capital introduced", "1000000"), m("drawings", "Drawings", "100000"), m("profit", "Retained profit", "300000")],
  [mo("Owner's equity", "capital-drawings+profit")], "Equity = Capital − Drawings + Retained profit")
C("shareholders_funds", "Shareholders' Funds", CAT, "Share capital plus reserves.", "shareholders funds net worth",
  [m("equity_capital", "Equity share capital", "1000000"), m("preference", "Preference share capital", "200000"),
   m("reserves", "Reserves & surplus", "500000")],
  [mo("Shareholders' funds", "sum(equity_capital,preference,reserves)")], "Funds = Share capital + Reserves and surplus")
C("working_capital", "Working Capital", CAT, "Current assets less current liabilities.", "working capital liquidity",
  [m("ca", "Current assets", "500000"), m("cl", "Current liabilities", "300000")],
  [mo("Working capital", "ca-cl"), ra("Current ratio (x)", "ca/cl")], "Working capital = Current assets − Current liabilities", home=True)
C("capital_employed", "Capital Employed", CAT, "Long-term funds used in the business.", "capital employed",
  [m("equity", "Shareholders' funds", "1200000"), m("long_debt", "Long-term debt", "600000")],
  [mo("Capital employed", "equity+long_debt"), mo("Alternative (total assets − current liabilities)", "equity+long_debt")],
  "Capital employed = Shareholders' funds + Long-term debt")
C("total_liabilities", "Total Liabilities", CAT, "Current and non-current liabilities combined.",
  "total liabilities", [m("current", "Current liabilities", "260000"), m("noncurrent", "Non-current liabilities", "950000")],
  [mo("Total liabilities", "current+noncurrent")], "Total liabilities = Current + Non-current")
C("balance_sheet_verification", "Balance Sheet Verification", CAT, "Check that assets equal liabilities plus equity.",
  "balance sheet verification mismatch", [m("assets", "Total assets", "1500000"), m("liabilities", "Total liabilities", "500000"),
                                          m("equity", "Owner's equity", "1000000")],
  [mo("Assets", "assets"), mo("Liabilities + equity", "liabilities+equity"),
   mo("Difference", "assets-liabilities-equity"), nu("Balanced?", "if(abs(assets-liabilities-equity)<0.01,1,0)")],
  "Difference = Assets − (Liabilities + Equity)")
C("outstanding_expenses", "Outstanding Expenses", CAT, "Expense for the period including unpaid amounts.",
  "outstanding expenses accrual", [m("paid", "Expense paid", "100000"), m("opening", "Opening outstanding", "10000"),
                                   m("closing", "Closing outstanding", "15000")],
  [mo("Expense for the period", "paid+closing-opening")], "Expense = Paid + Closing outstanding − Opening outstanding")
C("prepaid_expenses", "Prepaid Expenses", CAT, "Expense consumed during the period.",
  "prepaid expenses", [m("paid", "Expense paid", "120000"), m("opening", "Opening prepaid", "10000"),
                       m("closing", "Closing prepaid", "15000")],
  [mo("Expense for the period", "paid+opening-closing")], "Expense = Paid + Opening prepaid − Closing prepaid")
C("accrued_income", "Accrued Income", CAT, "Income earned during the period including receivables.",
  "accrued income", [m("received", "Income received", "200000"), m("opening", "Opening accrued", "10000"),
                     m("closing", "Closing accrued", "15000")],
  [mo("Income for the period", "received+closing-opening")], "Income = Received + Closing accrued − Opening accrued")
C("unearned_income", "Unearned Income", CAT, "Income earned after adjusting advance receipts.",
  "unearned income deferred", [m("received", "Income received in advance", "120000"), m("opening", "Opening unearned", "20000"),
                               m("closing", "Closing unearned", "30000")],
  [mo("Income earned", "received+opening-closing")], "Income earned = Received + Opening unearned − Closing unearned")
C("bad_debts", "Bad Debts", CAT, "Revised receivables after writing off bad debts.", "bad debts write off",
  [m("debtors", "Trade receivables", "200000"), m("bad", "Bad debts written off", "10000")],
  [mo("Revised receivables", "debtors-bad")], "Revised receivables = Debtors − Bad debts")
C("provision_doubtful_debts", "Provision for Doubtful Debts", CAT, "Provision and net receivables.",
  "provision doubtful debts pdd", [m("debtors", "Trade receivables", "200000"), p("rate", "Provision %", "5")],
  [mo("Provision", "partpct(debtors,rate)"), mo("Net receivables", "debtors-partpct(debtors,rate)")],
  "Provision = Debtors × Rate ÷ 100")
C("depreciation_adjustment", "Depreciation Adjustment", CAT, "Asset value after providing depreciation.",
  "depreciation adjustment final accounts", [m("asset", "Asset value", "500000"), p("rate", "Depreciation %", "10")],
  [mo("Depreciation", "partpct(asset,rate)"), mo("Adjusted asset value", "asset-partpct(asset,rate)")],
  "Adjusted value = Asset × (1 − Depreciation %)")
C("closing_stock_adjustment", "Closing Stock Adjustment", CAT, "Effect of unrecorded closing stock on profit.",
  "closing stock adjustment", [m("stock", "Closing stock", "80000"), m("recorded", "Already recorded in purchases", "0")],
  [mo("Net adjustment to profit", "stock-recorded")], "Adjustment = Closing stock − Amount already recorded")
C("interest_capital_fin", "Interest on Capital (Final Accounts)", CAT, "Interest on capital adjusted in final accounts.",
  "interest capital adjustment", [m("capital", "Capital", "500000"), p("rate", "Rate %", "10"), n("months", "Months", "12")],
  [mo("Interest", "capital*rate/100*months/12")], "Interest = Capital × Rate × Months ÷ 1200")
C("interest_drawings_fin", "Interest on Drawings (Final Accounts)", CAT, "Interest on drawings adjusted in final accounts.",
  "interest drawings adjustment", [m("drawings", "Drawings", "100000"), p("rate", "Rate %", "10"), n("months", "Average months", "6")],
  [mo("Interest", "drawings*rate/100*months/12")], "Interest = Drawings × Rate × Average months ÷ 1200")

# ---------------- H. Accounting Ratios ----------------
CAT = "Accounting Ratios"
C("current_ratio", "Current Ratio", CAT, "Current assets divided by current liabilities.",
  "current ratio liquidity", [m("ca", "Current assets", "500000"), m("cl", "Current liabilities", "250000")],
  [ra("Current ratio", "ca/cl")], "Current ratio = Current assets ÷ Current liabilities", home=True,
  steps=["Current assets = {{m:ca}}", "Current liabilities = {{m:cl}}",
         "Current ratio = {{r:ca}} : {{r:cl}} = {{n:ca/cl}} : 1"])
C("quick_ratio", "Quick Ratio", CAT, "Liquid assets divided by current liabilities.",
  "quick ratio acid test liquidity", [m("ca", "Current assets", "500000"), m("inventory", "Inventory", "200000"),
                                      m("prepaid", "Prepaid expenses", "20000"), m("cl", "Current liabilities", "250000")],
  [ra("Quick ratio", "(ca-inventory-prepaid)/cl")], "Quick ratio = (Current assets − Inventory − Prepaid) ÷ Current liabilities")
C("cash_ratio", "Cash Ratio", CAT, "Cash and cash equivalents divided by current liabilities.",
  "cash ratio liquidity", [m("cash", "Cash & bank", "100000"), m("securities", "Marketable securities", "50000"),
                           m("cl", "Current liabilities", "250000")],
  [ra("Cash ratio", "(cash+securities)/cl")], "Cash ratio = (Cash + Securities) ÷ Current liabilities")
C("debt_equity_ratio", "Debt-Equity Ratio", CAT, "Long-term debt divided by shareholders' funds.",
  "debt equity ratio solvency", [m("debt", "Long-term debt", "600000"), m("equity", "Shareholders' funds", "900000")],
  [ra("Debt-equity ratio", "debt/equity")], "Debt-equity = Long-term debt ÷ Equity")
C("total_assets_debt_ratio", "Total Assets to Debt Ratio", CAT, "Total assets per unit of long-term debt.",
  "total assets debt ratio solvency", [m("assets", "Total assets", "1500000"), m("debt", "Long-term debt", "600000")],
  [ra("Ratio", "assets/debt")], "Ratio = Total assets ÷ Long-term debt")
C("proprietary_ratio", "Proprietary Ratio", CAT, "Shareholders' funds as a share of total assets.",
  "proprietary ratio equity", [m("equity", "Shareholders' funds", "900000"), m("assets", "Total assets", "1500000")],
  [pc("Proprietary ratio", "equity/assets*100")], "Proprietary ratio = Equity ÷ Total assets × 100")
C("interest_coverage_ratio", "Interest Coverage Ratio", CAT, "EBIT divided by interest expense.",
  "interest coverage times", [m("ebit", "EBIT", "300000"), m("interest", "Interest expense", "50000")],
  [ra("Coverage (times)", "ebit/interest")], "Coverage = EBIT ÷ Interest expense")
C("debt_capital_employed_ratio", "Debt to Capital Employed", CAT, "Debt as a proportion of capital employed.",
  "debt capital employed", [m("debt", "Long-term debt", "600000"), m("capital", "Capital employed", "1500000")],
  [pc("Debt to capital employed", "debt/capital*100")], "Ratio = Debt ÷ Capital employed × 100")
C("inventory_turnover", "Inventory Turnover Ratio", CAT, "Cost of goods sold divided by average inventory.",
  "inventory turnover stock", [m("cogs", "Cost of goods sold", "700000"), m("opening", "Opening inventory", "150000"),
                               m("closing", "Closing inventory", "100000")],
  [ra("Turnover (times)", "cogs/((opening+closing)/2)"), nu("Average inventory", "(opening+closing)/2")],
  "Turnover = COGS ÷ Average inventory")
C("receivables_turnover", "Trade Receivables Turnover", CAT, "Net credit sales divided by average receivables.",
  "debtors turnover receivables", [m("sales", "Net credit sales", "1000000"), m("opening", "Opening receivables", "150000"),
                                   m("closing", "Closing receivables", "250000")],
  [ra("Turnover (times)", "sales/((opening+closing)/2)"), nu("Average receivables", "(opening+closing)/2")],
  "Turnover = Net credit sales ÷ Average receivables")
C("payables_turnover", "Trade Payables Turnover", CAT, "Net credit purchases divided by average payables.",
  "creditors turnover payables", [m("purchases", "Net credit purchases", "600000"), m("opening", "Opening payables", "100000"),
                                  m("closing", "Closing payables", "150000")],
  [ra("Turnover (times)", "purchases/((opening+closing)/2)"), nu("Average payables", "(opening+closing)/2")],
  "Turnover = Net credit purchases ÷ Average payables")
C("working_capital_turnover", "Working Capital Turnover", CAT, "Sales divided by working capital.",
  "working capital turnover", [m("sales", "Sales", "1000000"), m("wc", "Working capital", "200000")],
  [ra("Turnover (times)", "sales/wc")], "Turnover = Sales ÷ Working capital")
C("fixed_assets_turnover", "Fixed Assets Turnover", CAT, "Sales divided by net fixed assets.",
  "fixed assets turnover", [m("sales", "Sales", "1000000"), m("assets", "Net fixed assets", "800000")],
  [ra("Turnover (times)", "sales/assets")], "Turnover = Sales ÷ Net fixed assets")
C("current_assets_turnover", "Current Assets Turnover", CAT, "Sales divided by current assets.",
  "current assets turnover", [m("sales", "Sales", "1000000"), m("assets", "Current assets", "500000")],
  [ra("Turnover (times)", "sales/assets")], "Turnover = Sales ÷ Current assets")
C("capital_employed_turnover", "Capital Employed Turnover", CAT, "Sales divided by capital employed.",
  "capital employed turnover", [m("sales", "Sales", "1000000"), m("capital", "Capital employed", "1200000")],
  [ra("Turnover (times)", "sales/capital")], "Turnover = Sales ÷ Capital employed")
C("gross_profit_ratio", "Gross Profit Ratio", CAT, "Gross profit as a percentage of net sales.",
  "gross profit ratio gp ratio", [m("gp", "Gross profit", "300000"), m("sales", "Net sales", "1000000")],
  [pc("Gross profit ratio", "gp/sales*100")], "GP ratio = Gross profit ÷ Net sales × 100")
C("operating_ratio", "Operating Ratio", CAT, "Operating cost as a percentage of net sales.",
  "operating ratio", [m("cogs", "Cost of goods sold", "700000"), m("opex", "Operating expenses", "150000"),
                      m("sales", "Net sales", "1000000")],
  [pc("Operating ratio", "(cogs+opex)/sales*100")], "Operating ratio = (COGS + Operating expenses) ÷ Net sales × 100")
C("operating_profit_ratio", "Operating Profit Ratio", CAT, "Operating profit as a percentage of net sales.",
  "operating profit ratio", [m("op", "Operating profit", "150000"), m("sales", "Net sales", "1000000")],
  [pc("Operating profit ratio", "op/sales*100")], "Operating profit ratio = Operating profit ÷ Net sales × 100")
C("net_profit_ratio", "Net Profit Ratio", CAT, "Net profit as a percentage of net sales.",
  "net profit ratio npm", [m("np", "Net profit", "100000"), m("sales", "Net sales", "1000000")],
  [pc("Net profit ratio", "np/sales*100")], "Net profit ratio = Net profit ÷ Net sales × 100")
C("return_on_capital_employed", "Return on Capital Employed", CAT, "EBIT as a percentage of capital employed.",
  "roce return capital employed", [m("ebit", "EBIT", "300000"), m("capital", "Capital employed", "1500000")],
  [pc("ROCE", "ebit/capital*100")], "ROCE = EBIT ÷ Capital employed × 100")
C("return_on_investment", "Return on Investment", CAT, "Return as a percentage of investment.",
  "roi return investment", [m("return", "Return", "200000"), m("investment", "Investment", "1000000")],
  [pc("ROI", "return/investment*100")], "ROI = Return ÷ Investment × 100", home=True)
C("return_on_equity", "Return on Equity", CAT, "Net profit as a percentage of shareholders' funds.",
  "roe return equity", [m("np", "Net profit", "180000"), m("equity", "Shareholders' funds", "900000")],
  [pc("ROE", "np/equity*100")], "ROE = Net profit ÷ Shareholders' funds × 100")
C("earnings_per_share", "Earnings Per Share", CAT, "Profit available per equity share.",
  "eps earnings per share", [m("np", "Net profit", "500000"), m("pref", "Preference dividend", "50000"),
                             n("shares", "Equity shares", "100000")],
  [mo("EPS", "(np-pref)/shares")], "EPS = (Net profit − Preference dividend) ÷ Number of equity shares")
C("average_inventory", "Average Inventory", CAT, "Mean of opening and closing inventory.",
  "average inventory", [m("opening", "Opening inventory", "150000"), m("closing", "Closing inventory", "100000")],
  [mo("Average inventory", "(opening+closing)/2")], "Average = (Opening + Closing) ÷ 2")
C("average_receivables", "Average Receivables", CAT, "Mean of opening and closing receivables.",
  "average receivables debtors", [m("opening", "Opening receivables", "150000"), m("closing", "Closing receivables", "250000")],
  [mo("Average receivables", "(opening+closing)/2")], "Average = (Opening + Closing) ÷ 2")
C("average_payables", "Average Payables", CAT, "Mean of opening and closing payables.",
  "average payables creditors", [m("opening", "Opening payables", "100000"), m("closing", "Closing payables", "150000")],
  [mo("Average payables", "(opening+closing)/2")], "Average = (Opening + Closing) ÷ 2")
C("ebit_calc", "EBIT Calculator", CAT, "Earnings before interest and tax.",
  "ebit operating profit", [m("np", "Net profit", "200000"), m("tax", "Tax", "60000"), m("interest", "Interest", "40000")],
  [mo("EBIT", "np+tax+interest")], "EBIT = Net profit + Tax + Interest")
C("quick_assets", "Quick Assets", CAT, "Current assets excluding inventory and prepaid items.",
  "quick assets liquid", [m("ca", "Current assets", "500000"), m("inventory", "Inventory", "200000"), m("prepaid", "Prepaid", "20000")],
  [mo("Quick assets", "ca-inventory-prepaid")], "Quick assets = Current assets − Inventory − Prepaid")
C("capital_employed_calc", "Capital Employed Calculator", CAT, "Capital employed from assets and current liabilities.",
  "capital employed", [m("assets", "Total assets", "1500000"), m("cl", "Current liabilities", "300000")],
  [mo("Capital employed", "assets-cl")], "Capital employed = Total assets − Current liabilities")
C("average_capital_employed", "Average Capital Employed", CAT, "Mean of opening and closing capital employed.",
  "average capital employed", [m("opening", "Opening capital employed", "1200000"), m("closing", "Closing capital employed", "1500000")],
  [mo("Average capital employed", "(opening+closing)/2")], "Average = (Opening + Closing) ÷ 2")
C("net_credit_sales", "Net Credit Sales", CAT, "Credit sales less returns and allowances.",
  "net credit sales", [m("credit_sales", "Credit sales", "1200000"), m("returns", "Sales returns", "50000")],
  [mo("Net credit sales", "credit_sales-returns")], "Net credit sales = Credit sales − Returns")
C("net_credit_purchases", "Net Credit Purchases", CAT, "Credit purchases less returns and allowances.",
  "net credit purchases", [m("credit_purchases", "Credit purchases", "700000"), m("returns", "Purchase returns", "30000")],
  [mo("Net credit purchases", "credit_purchases-returns")], "Net credit purchases = Credit purchases − Returns")

# ---------------- I. Cash Flow Statement ----------------
CAT = "Cash Flow Statement"
C("operating_profit_before_wc", "Operating Profit before Working Capital Changes", CAT,
  "Adjust net profit for non-cash and non-operating items.", "operating profit working capital cash flow",
  [m("np", "Net profit before tax", "300000"), m("depreciation", "Depreciation", "80000"),
   m("interest", "Interest paid", "50000"), m("other", "Other non-cash charges", "10000")],
  [mo("Operating profit before WC changes", "np+depreciation+interest+other")],
  "Operating profit = Net profit before tax + Non-cash charges + Interest")
C("changes_current_assets", "Changes in Current Assets", CAT, "Increase or decrease in current assets.",
  "change current assets cash flow", [m("opening", "Opening current assets", "400000"), m("closing", "Closing current assets", "500000")],
  [mo("Increase", "max(0,closing-opening)"), mo("Decrease", "max(0,opening-closing)"), mo("Net change", "closing-opening")],
  "Change = Closing − Opening")
C("changes_current_liabilities", "Changes in Current Liabilities", CAT, "Increase or decrease in current liabilities.",
  "change current liabilities cash flow", [m("opening", "Opening current liabilities", "200000"), m("closing", "Closing current liabilities", "260000")],
  [mo("Increase", "max(0,closing-opening)"), mo("Decrease", "max(0,opening-closing)"), mo("Net change", "closing-opening")],
  "Change = Closing − Opening")
C("cash_generated_operations", "Cash Generated from Operations", CAT,
  "Operating profit adjusted for working capital movement.", "cash generated operations",
  [m("op", "Operating profit before WC", "440000"), m("ca_increase", "Increase in current assets", "100000"),
   m("ca_decrease", "Decrease in current assets", "0"), m("cl_increase", "Increase in current liabilities", "60000"),
   m("cl_decrease", "Decrease in current liabilities", "0")],
  [mo("Cash generated from operations", "op-ca_increase+ca_decrease+cl_increase-cl_decrease")],
  "Cash = Operating profit − ↑CA + ↓CA + ↑CL − ↓CL")
C("tax_paid", "Tax Paid", CAT, "Net tax paid during the period.", "tax paid cash flow",
  [m("provision", "Tax provision", "100000"), m("refund", "Tax refund", "10000"), m("opening", "Opening tax payable", "20000"),
   m("closing", "Closing tax payable", "30000")],
  [mo("Tax paid", "provision-refund+opening-closing")], "Tax paid = Provision − Refund + Opening payable − Closing payable")
C("net_cash_operating", "Net Cash from Operating Activities", CAT, "Cash generated less tax paid.",
  "net cash operating", [m("generated", "Cash generated from operations", "400000"), m("tax", "Tax paid", "90000")],
  [mo("Net cash from operating activities", "generated-tax")], "Net cash = Cash generated − Tax paid")
C("cash_investing", "Cash from Investing Activities", CAT, "Net cash used in or generated by investing.",
  "cash investing activities", [m("sale", "Sale of fixed assets", "100000"), m("purchase", "Purchase of fixed assets", "300000"),
                                m("investment", "Investments made", "50000"), m("interest_received", "Interest received", "20000")],
  [mo("Net cash from investing", "sale-purchase-investment+interest_received")],
  "Net cash = Sale proceeds − Purchases − Investments + Interest received")
C("cash_financing", "Cash from Financing Activities", CAT, "Net cash from shareholders and lenders.",
  "cash financing activities", [m("shares", "Proceeds from share issue", "500000"), m("borrowings", "New borrowings", "200000"),
                                m("repayment", "Loan repayment", "100000"), m("dividend", "Dividend paid", "50000")],
  [mo("Net cash from financing", "shares+borrowings-repayment-dividend")],
  "Net cash = Share proceeds + Borrowings − Repayments − Dividends")
C("net_increase_cash", "Net Increase in Cash", CAT, "Combined cash movement from all activities.",
  "net increase decrease cash", [m("operating", "Operating cash flow", "310000"), m("investing", "Investing cash flow", "-230000"),
                                 m("financing", "Financing cash flow", "550000")],
  [mo("Net increase in cash", "sum(operating,investing,financing)")], "Net change = Operating + Investing + Financing")
C("closing_cash", "Closing Cash Balance", CAT, "Closing cash from opening balance and net movement.",
  "closing cash balance", [m("opening", "Opening cash", "100000"), m("net", "Net increase/(decrease)", "630000")],
  [mo("Closing cash", "opening+net")], "Closing cash = Opening cash + Net movement")
C("indirect_cash_flow", "Indirect Cash Flow Builder", CAT,
  "Build net cash from operations and closing cash using the indirect method.",
  "indirect method cash flow builder", [m("np", "Net profit before tax", "300000"), m("depreciation", "Depreciation", "80000"),
                                        m("ca_increase", "Increase in current assets", "100000"), m("cl_increase", "Increase in current liabilities", "60000"),
                                        m("tax", "Tax paid", "90000"), m("investing", "Investing cash flow", "-230000"),
                                        m("financing", "Financing cash flow", "550000"), m("opening_cash", "Opening cash", "100000")],
  [mo("Operating profit before WC", "np+depreciation"), mo("Cash from operations", "np+depreciation-ca_increase+cl_increase-tax"),
   mo("Net cash movement", "np+depreciation-ca_increase+cl_increase-tax+investing+financing"),
   mo("Closing cash", "opening_cash+np+depreciation-ca_increase+cl_increase-tax+investing+financing")],
  "Net cash = Operating + Investing + Financing · Closing = Opening + Net cash",
  note="Uses the indirect method; signs for investing and financing flows are entered by the user.")

emit("/data/user/0/ai.antigem/files/home/AndroidProjects/ca-calculator/app/src/main/java/com/antigem/cacalculator/engine/LibraryFinance.kt", "financeCalculators")

"""GST / Indian taxation and banking / financial mathematics calculators."""
from emit import C, m, n, p, s, t, D, mo, nu, pc, ra, dt, emit

FY = s("fy", "Financial year", ["FY 2024-25 (AY 2025-26)|1", "FY 2025-26 (AY 2026-27)|2"], "2")
REG = s("regime", "Tax regime", ["New regime (default)|1", "Old regime (deductions)|2"], "1")
SCOPE = s("scope", "Supply type", ["Intra-state (CGST + SGST)|1", "Inter-state (IGST)|2"], "1")
GSTR = s("rate", "GST rate", ["0%|0", "5%|5", "12%|12", "18%|18", "28%|28"], "18")

# ---------------- J. GST and Indian Taxation ----------------
CAT = "GST & Indian Taxation"
C("gst_calculation", "GST Calculation", CAT, "Split GST into CGST, SGST or IGST.",
  "gst cgst sgst igst tax", [m("taxable", "Taxable value", "10000"), GSTR, SCOPE],
  [mo("CGST", "if(scope==1,taxable*rate/200,0)"), mo("SGST", "if(scope==1,taxable*rate/200,0)"),
   mo("IGST", "if(scope==2,taxable*rate/100,0)"), mo("Total GST", "taxable*rate/100"),
   mo("Invoice total", "taxable*(1+rate/100)")],
  "Intra-state: CGST = SGST = Taxable × Rate ÷ 200 · Inter-state: IGST = Taxable × Rate ÷ 100", home=True,
  steps=["Taxable value = {{m:taxable}}, GST rate = {{r:rate}}%",
         "Total GST = {{m:taxable*rate/100}}",
         "CGST = {{m:if(scope==1,taxable*rate/200,0)}} · SGST = {{m:if(scope==1,taxable*rate/200,0)}} · IGST = {{m:if(scope==2,taxable*rate/100,0)}}"],
  note="Verify the rate and supply type against the current GST law and your invoice.")
C("cgst", "CGST Calculator", CAT, "Central GST component for an intra-state supply.",
  "cgst central gst", [m("taxable", "Taxable value", "10000"), GSTR],
  [mo("CGST", "taxable*rate/200")], "CGST = Taxable value × Rate ÷ 200")
C("sgst", "SGST Calculator", CAT, "State GST component for an intra-state supply.",
  "sgst state gst", [m("taxable", "Taxable value", "10000"), GSTR],
  [mo("SGST", "taxable*rate/200")], "SGST = Taxable value × Rate ÷ 200")
C("igst", "IGST Calculator", CAT, "Integrated GST for an inter-state supply.",
  "igst integrated gst", [m("taxable", "Taxable value", "10000"), GSTR],
  [mo("IGST", "taxable*rate/100")], "IGST = Taxable value × Rate ÷ 100")
C("gst_inclusive", "GST-Inclusive Price", CAT, "Extract taxable value and GST from an inclusive price.",
  "gst inclusive price reverse", [m("inclusive", "GST-inclusive amount", "11800"), s("rate", "GST rate", ["0%|0", "5%|5", "12%|12", "18%|18", "28%|28"], "18")],
  [mo("Taxable value", "basefrompct(inclusive,rate)"), mo("GST amount", "inclusive-basefrompct(inclusive,rate)")],
  "Taxable = Inclusive amount ÷ (1 + Rate ÷ 100)", home=True)
C("gst_exclusive", "GST-Exclusive Price", CAT, "Add GST to a taxable value.",
  "gst exclusive plus", [m("taxable", "Taxable value", "10000"), GSTR],
  [mo("GST", "partpct(taxable,rate)"), mo("Total", "taxable*(1+rate/100)")],
  "Total = Taxable × (1 + Rate ÷ 100)")
C("taxable_value", "Taxable Value", CAT, "Value after trade discount for GST computation.",
  "taxable value discount gst", [m("gross", "Gross amount", "10000"), p("discount", "Discount %", "10")],
  [mo("Taxable value", "gross*(1-discount/100)")], "Taxable value = Gross amount × (1 − Discount %)")
C("reverse_charge", "Reverse Charge GST", CAT, "GST payable by the recipient under reverse charge.",
  "reverse charge rcm gst", [m("value", "Value of supply", "10000"), GSTR],
  [mo("GST payable under RCM", "partpct(value,rate)")], "GST = Value × Rate ÷ 100",
  note="Liability under reverse charge depends on the notified category of supply.")
C("input_tax_credit", "Input Tax Credit", CAT, "ITC available from purchases and GST payable.",
  "itc input tax credit", [m("purchase_gst", "GST paid on purchases", "12000"), m("sales_gst", "GST collected on sales", "18000")],
  [mo("Input tax credit", "purchase_gst"), mo("Net GST payable", "max(0,sales_gst-purchase_gst)"),
   mo("Credit carried forward", "max(0,purchase_gst-sales_gst)")],
  "Net payable = Output GST − Input tax credit")
C("net_gst_payable", "Net GST Payable", CAT, "Final GST liability after ITC and earlier payments.",
  "net gst payable liability", [m("output", "Output GST", "50000"), m("itc", "Input tax credit", "35000"),
                                m("paid", "GST already paid", "5000")],
  [mo("Net payable", "max(0,output-itc-paid)"), mo("Excess credit", "max(0,itc+paid-output)")],
  "Net payable = Output GST − ITC − Tax already paid")
C("gst_invoice", "GST Invoice Calculator", CAT, "Line-item totals, GST and invoice total.",
  "gst invoice bill", [m("rate_per_unit", "Rate per unit", "500"), n("qty", "Quantity", "20"),
                       p("discount", "Discount %", "5"), GSTR],
  [mo("Taxable value", "rate_per_unit*qty*(1-discount/100)"), mo("GST amount", "rate_per_unit*qty*(1-discount/100)*rate/100"),
   mo("Invoice total", "rate_per_unit*qty*(1-discount/100)*(1+rate/100)")],
  "Taxable = Rate × Qty × (1−Discount%) · Total = Taxable × (1+GST%)")
C("multiple_gst_rates", "Multiple GST Rates", CAT, "Combined GST on goods taxed at different rates.",
  "multiple gst rates", [m("a5", "Value @ 5%", "10000"), m("a12", "Value @ 12%", "10000"),
                         m("a18", "Value @ 18%", "10000"), m("a28", "Value @ 28%", "5000")],
  [mo("GST @ 5%", "partpct(a5,5)"), mo("GST @ 12%", "partpct(a12,12)"), mo("GST @ 18%", "partpct(a18,18)"),
   mo("GST @ 28%", "partpct(a28,28)"), mo("Total GST", "partpct(a5,5)+partpct(a12,12)+partpct(a18,18)+partpct(a28,28)"),
   mo("Grand total", "a5+a12+a18+a28+partpct(a5,5)+partpct(a12,12)+partpct(a18,18)+partpct(a28,28)")],
  "Total GST = Σ(Value × Rate ÷ 100)")
C("taxable_exempt_supplies", "Taxable & Exempt Supplies", CAT, "GST when some supplies are exempt.",
  "taxable exempt supplies gst", [m("taxable", "Taxable supplies", "100000"), m("exempt", "Exempt supplies", "20000"), GSTR],
  [mo("Total supplies", "taxable+exempt"), mo("GST on taxable", "taxable*rate/100"),
   pc("Exempt share %", "exempt/(taxable+exempt)*100")], "GST is charged only on taxable supplies")
C("tds", "TDS Calculator", CAT, "Tax deducted at source on a payment.",
  "tds tax deducted source", [m("amount", "Payment amount", "100000"),
                              s("rate", "TDS rate", ["1%|1", "2%|2", "5%|5", "10%|10", "20%|20", "30%|30"], "10")],
  [mo("TDS amount", "partpct(amount,rate)"), mo("Net payment", "amount-partpct(amount,rate)")],
  "TDS = Payment × Rate ÷ 100", note="The applicable rate depends on the section and the payee — verify before use.")
C("tcs", "TCS Calculator", CAT, "Tax collected at source on a sale.",
  "tcs tax collected source", [m("amount", "Sale consideration", "100000"), s("rate", "TCS rate", ["0.1%|0.1", "1%|1", "5%|5", "20%|20"], "1")],
  [mo("TCS amount", "partpct(amount,rate)"), mo("Invoice total", "amount+partpct(amount,rate)")],
  "TCS = Consideration × Rate ÷ 100")
C("gross_up", "Gross-Up Calculator", CAT, "Gross amount needed to yield a net amount after TDS.",
  "gross up tds net", [m("net", "Net amount required", "90000"), p("rate", "TDS rate %", "10")],
  [mo("Gross amount", "basefrompct(net,rate)"), mo("TDS", "basefrompct(net,rate)-net")],
  "Gross = Net ÷ (1 − TDS rate ÷ 100)")
C("net_payment", "Net Payment after Deduction", CAT, "Amount payable after TDS or other deduction.",
  "net payment tds deduction", [m("gross", "Gross amount", "100000"), p("rate", "Deduction %", "10")],
  [mo("Deduction", "partpct(gross,rate)"), mo("Net payment", "gross-partpct(gross,rate)")],
  "Net = Gross × (1 − Deduction %)")
C("gross_total_income", "Gross Total Income", CAT, "Total income before deductions.",
  "gross total income gti", [m("salary", "Income from salary", "800000"), m("business", "Business income", "300000"),
                             m("other", "Other sources", "50000")],
  [mo("Gross total income", "sum(salary,business,other)")], "GTI = Salary + Business + Other income")
C("taxable_income", "Taxable Income", CAT, "Income after deductions from gross total income.",
  "taxable income deductions", [m("gti", "Gross total income", "1150000"), m("deductions", "Total deductions", "150000")],
  [mo("Taxable income", "max(0,gti-deductions)")], "Taxable income = GTI − Deductions")
C("deductions", "Deductions Calculator", CAT, "Total eligible deductions under common sections.",
  "deductions 80c 80d tax", [m("eighty_c", "Section 80C", "150000"), m("eighty_d", "Section 80D", "25000"),
                             m("eighty_g", "Section 80G", "10000"), m("other", "Other deductions", "0")],
  [mo("Total deductions", "sum(eighty_c,eighty_d,eighty_g,other)")], "Total = Sum of eligible deductions",
  note="Limits and eligibility depend on the regime and assessment year — verify before claiming.")
C("exemptions", "Exemptions Calculator", CAT, "Total exempt income such as HRA and allowances.",
  "exemptions hra allowances", [m("hra", "HRA exemption", "120000"), m("allowances", "Other exempt allowances", "50000"),
                                m("other", "Other exempt income", "0")],
  [mo("Total exemptions", "sum(hra,allowances,other)")], "Total = Sum of exempt components")
C("tax_liability", "Income Tax Liability", CAT, "Tax on taxable income using the selected FY and regime.",
  "income tax liability slab regime", [m("taxable", "Taxable income", "1200000"), FY, REG],
  [mo("Income tax before rebate", "incometax(taxable,fy,regime)"),
   mo("Rebate", "rebate(incometax(taxable,fy,regime),taxable,fy,regime)"),
   mo("Tax after rebate", "max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime))"),
   mo("Surcharge", "surcharge(max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime)),taxable)"),
   mo("Health & education cess", "cess(max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime))+surcharge(max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime)),taxable))"),
   mo("Total tax liability", "max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime))+surcharge(max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime)),taxable)+cess(max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime))+surcharge(max(0,incometax(taxable,fy,regime)-rebate(incometax(taxable,fy,regime),taxable,fy,regime)),taxable))")],
  "Tax = Slab rates − Rebate + Surcharge + 4% cess",
  note="Rates are versioned in TaxRules. Verify against the applicable Finance Act before relying on the result.", home=True)
C("rebate", "Tax Rebate", CAT, "Rebate under section 87A for eligible income.",
  "rebate 87a tax", [m("tax", "Tax before rebate", "60000"), m("income", "Taxable income", "700000"), FY, REG],
  [mo("Rebate", "rebate(tax,income,fy,regime)"), mo("Tax after rebate", "max(0,tax-rebate(tax,income,fy,regime))")],
  "Rebate = Tax (capped) when income is within the rebate limit")
C("surcharge", "Surcharge Calculator", CAT, "Surcharge on income tax for higher incomes.",
  "surcharge tax", [m("tax", "Tax after rebate", "500000"), m("income", "Taxable income", "6000000")],
  [pc("Surcharge rate", "if(income>50000000,30,if(income>20000000,25,if(income>10000000,15,if(income>5000000,10,0))))"),
   mo("Surcharge", "surcharge(tax,income)")], "Surcharge = Tax × Applicable rate",
  note="Surcharge rates and caps differ by regime and year — verify the rule set.")
C("health_education_cess", "Health & Education Cess", CAT, "Four percent cess on tax plus surcharge.",
  "cess health education", [m("tax", "Tax plus surcharge", "100000")],
  [mo("Cess", "cess(tax)"), mo("Total", "tax+cess(tax)")], "Cess = (Tax + Surcharge) × 4%")
C("advance_tax", "Advance Tax Calculator", CAT, "Installments due for each quarter.",
  "advance tax installments", [m("annual_tax", "Estimated annual tax", "200000"), m("paid", "Advance tax already paid", "40000")],
  [mo("Balance advance tax", "max(0,annual_tax-paid)"), mo("Each remaining installment (equal)", "max(0,annual_tax-paid)/4")],
  "Installment = Balance tax ÷ Remaining installments",
  note="Statutory installment percentages (15/45/75/100) should be applied for the relevant quarter.")
C("self_assessment_tax", "Self-Assessment Tax", CAT, "Tax payable after TDS and advance tax.",
  "self assessment tax", [m("total_tax", "Total tax liability", "300000"), m("tds", "TDS", "100000"),
                          m("advance", "Advance tax", "150000")],
  [mo("Self-assessment tax", "max(0,total_tax-tds-advance)"), mo("Refund", "max(0,tds+advance-total_tax)")],
  "SAT = Total tax − TDS − Advance tax (if positive)")
C("tds_adjustment", "TDS Adjustment", CAT, "Refund or balance after adjusting TDS.",
  "tds adjustment refund", [m("tax", "Tax liability", "250000"), m("tds", "TDS deducted", "200000")],
  [mo("Refund", "max(0,tds-tax)"), mo("Additional tax payable", "max(0,tax-tds)")],
  "Difference = Tax liability − TDS")
C("capital_gains", "Capital Gains", CAT, "Short or long-term capital gain on sale of an asset.",
  "capital gains stcg ltg indexation", [m("sale", "Sale consideration", "1500000"), m("cost", "Cost of acquisition", "1000000"),
                                       s("type", "Holding type", ["Short-term|1", "Long-term|2"]),
                                       n("index", "Cost inflation index (current ÷ base)", "125")],
  [mo("Indexed cost (long-term)", "cost*index/100"),
   mo("Capital gain", "if(type==1,sale-cost,sale-cost*index/100)"),
   pc("Gain %", "if(type==1,(sale-cost)/cost*100,(sale-cost*index/100)/(cost*index/100)*100)")],
  "STCG = Sale − Cost · LTCG with indexation = Sale − (Cost × Index ratio)",
  note="Holding periods, index numbers and tax rates are jurisdiction and year specific — verify before use.")

# ---------------- K. Banking and Financial Mathematics ----------------
CAT = "Banking & Financial Mathematics"
FREQ = s("freq", "Compounding frequency", ["Annual|1", "Half-yearly|2", "Quarterly|4", "Monthly|12", "Daily|365"], "4")
C("simple_interest", "Simple Interest", CAT, "Simple interest and maturity amount.",
  "simple interest si", [m("principal", "Principal", "100000"), p("rate", "Rate % p.a.", "10"), n("years", "Years", "3")],
  [mo("Interest", "principal*rate/100*years"), mo("Amount", "principal*(1+rate/100*years)")],
  "SI = P × R × N ÷ 100 · Amount = P + SI", steps=["P = {{m:principal}}, R = {{r:rate}}%, N = {{r:years}} years",
                                                    "SI = {{m:principal*rate/100*years}}", "Amount = {{m:principal+principal*rate/100*years}}"], home=True)
C("compound_interest", "Compound Interest", CAT, "CI with selectable compounding frequency.",
  "compound interest ci", [m("principal", "Principal", "100000"), p("rate", "Rate % p.a.", "10"),
                           n("years", "Years", "3"), FREQ],
  [mo("Amount", "principal*(1+rate/(100*freq))^(freq*years)"),
   mo("Compound interest", "principal*(1+rate/(100*freq))^(freq*years)-principal")],
  "Amount = P × (1 + r ÷ n)^(n × t)", home=True)
C("annual_compounding", "Annual Compounding", CAT, "Compound interest compounded once a year.",
  "annual compounding", [m("principal", "Principal", "100000"), p("rate", "Rate %", "10"), n("years", "Years", "3")],
  [mo("Amount", "principal*(1+rate/100)^years"), mo("Interest", "principal*((1+rate/100)^years-1)")],
  "Amount = P × (1 + r)^n")
C("half_yearly_compounding", "Half-Yearly Compounding", CAT, "Compounding twice a year.",
  "half yearly compounding", [m("principal", "Principal", "100000"), p("rate", "Annual rate %", "10"), n("years", "Years", "3")],
  [mo("Amount", "principal*(1+rate/200)^(2*years)"), mo("Interest", "principal*((1+rate/200)^(2*years)-1)")],
  "Amount = P × (1 + r ÷ 2)^(2n)")
C("quarterly_compounding", "Quarterly Compounding", CAT, "Compounding four times a year.",
  "quarterly compounding", [m("principal", "Principal", "100000"), p("rate", "Annual rate %", "10"), n("years", "Years", "3")],
  [mo("Amount", "principal*(1+rate/400)^(4*years)"), mo("Interest", "principal*((1+rate/400)^(4*years)-1)")],
  "Amount = P × (1 + r ÷ 4)^(4n)")
C("monthly_compounding", "Monthly Compounding", CAT, "Compounding twelve times a year.",
  "monthly compounding", [m("principal", "Principal", "100000"), p("rate", "Annual rate %", "12"), n("years", "Years", "3")],
  [mo("Amount", "principal*(1+rate/1200)^(12*years)"), mo("Interest", "principal*((1+rate/1200)^(12*years)-1)")],
  "Amount = P × (1 + r ÷ 12)^(12n)")
C("daily_compounding", "Daily Compounding", CAT, "Compounding 365 times a year.",
  "daily compounding", [m("principal", "Principal", "100000"), p("rate", "Annual rate %", "10"), n("years", "Years", "3")],
  [mo("Amount", "principal*(1+rate/36500)^(365*years)"), mo("Interest", "principal*((1+rate/36500)^(365*years)-1)")],
  "Amount = P × (1 + r ÷ 36500)^(365n)")
C("emi", "EMI Calculator", CAT, "Equated monthly instalment with total interest.",
  "emi loan installment home car", [m("principal", "Loan amount", "500000"), p("rate", "Annual interest rate %", "10"),
                                    n("months", "Tenure (months)", "60")],
  [mo("EMI", "emi(principal,rate,months)"), mo("Total interest", "emi(principal,rate,months)*months-principal"),
   mo("Total payment", "emi(principal,rate,months)*months")],
  "EMI = P × r × (1+r)^n ÷ ((1+r)^n − 1), r = annual rate ÷ 1200", home=True,
  steps=["Principal = {{m:principal}}, annual rate = {{r:rate}}%, tenure = {{r:months}} months",
         "Monthly rate r = {{r:rate}} ÷ 1200", "EMI = {{m:emi(principal,rate,months)}}",
         "Total interest = EMI × n − Principal = {{m:emi(principal,rate,months)*months-principal}}"])
C("loan_repayment", "Loan Repayment Schedule", CAT, "First-year EMI split summary.",
  "loan repayment schedule", [m("principal", "Loan amount", "500000"), p("rate", "Rate %", "10"), n("months", "Months", "60")],
  [mo("EMI", "emi(principal,rate,months)"), mo("Interest in month 1", "principal*rate/1200"),
   mo("Principal in month 1", "emi(principal,rate,months)-principal*rate/1200"),
   mo("Balance after month 1", "principal-(emi(principal,rate,months)-principal*rate/1200)")],
  "Interest = Opening balance × Monthly rate · Principal component = EMI − Interest")
C("loan_outstanding_balance", "Loan Outstanding Balance", CAT, "Balance after a number of payments.",
  "outstanding loan balance", [m("principal", "Original loan", "500000"), p("rate", "Rate %", "10"),
                               n("months", "Total months", "60"), n("paid", "Payments made", "24")],
  [mo("EMI", "emi(principal,rate,months)"),
   mo("Outstanding balance", "principal*(1+rate/1200)^paid-emi(principal,rate,months)*((1+rate/1200)^paid-1)/(rate/1200)")],
  "Balance = P(1+r)^k − EMI × ((1+r)^k − 1) ÷ r",
  note="For a zero-interest loan the balance is P − EMI × payments made; use a small positive rate here.")
C("principal_repayment", "Principal Repayment Component", CAT, "Principal portion of an EMI.",
  "principal component emi", [m("balance", "Opening balance", "500000"), p("rate", "Rate %", "10"), n("months", "Tenure", "60")],
  [mo("EMI", "emi(balance,rate,months)"), mo("Interest", "balance*rate/1200"),
   mo("Principal repaid", "emi(balance,rate,months)-balance*rate/1200")],
  "Principal component = EMI − Opening balance × Monthly rate")
C("interest_repayment", "Interest Repayment Component", CAT, "Interest portion of an EMI.",
  "interest component emi", [m("balance", "Opening balance", "500000"), p("rate", "Rate %", "10")],
  [mo("Monthly interest", "balance*rate/1200"), mo("Annual interest (first year approx.)", "balance*rate/100")],
  "Interest = Opening balance × Rate ÷ 1200")
C("amortization_schedule", "Amortization Schedule", CAT, "First four EMIs with principal and interest split.",
  "amortization schedule loan", [m("principal", "Loan amount", "500000"), p("rate", "Rate %", "10"), n("months", "Tenure", "60")],
  [mo("EMI", "emi(principal,rate,months)"),
   mo("Month 1 interest", "principal*rate/1200"), mo("Month 1 principal", "emi(principal,rate,months)-principal*rate/1200"),
   mo("Balance after month 1", "principal-(emi(principal,rate,months)-principal*rate/1200)"),
   mo("Month 2 interest", "(principal-(emi(principal,rate,months)-principal*rate/1200))*rate/1200"),
   mo("Month 2 principal", "emi(principal,rate,months)-(principal-(emi(principal,rate,months)-principal*rate/1200))*rate/1200")],
  "Each EMI: interest = opening balance × r; principal = EMI − interest")
C("fd_maturity", "Fixed Deposit Maturity", CAT, "Maturity value of a fixed deposit.",
  "fd fixed deposit maturity", [m("deposit", "Deposit amount", "100000"), p("rate", "Rate % p.a.", "7"),
                                n("years", "Years", "5"), FREQ],
  [mo("Maturity value", "deposit*(1+rate/(100*freq))^(freq*years)"),
   mo("Interest earned", "deposit*(1+rate/(100*freq))^(freq*years)-deposit")],
  "Maturity = Deposit × (1 + r ÷ n)^(n × t)")
C("rd_maturity", "Recurring Deposit Maturity", CAT, "Maturity value of a monthly recurring deposit.",
  "rd recurring deposit maturity", [m("monthly", "Monthly deposit", "5000"), p("rate", "Rate % p.a.", "8"), n("months", "Months", "24")],
  [mo("Maturity value", "monthly*((1+rate/1200)^months-1)/(rate/1200)"), mo("Total deposits", "monthly*months"),
   mo("Interest earned", "monthly*((1+rate/1200)^months-1)/(rate/1200)-monthly*months")],
  "Maturity = A × ((1+r)^n − 1) ÷ r",
  note="Assumes deposits at the end of each month and monthly compounding.")
C("present_value", "Present Value", CAT, "Present value of a future sum.",
  "pv present value discount", [m("future", "Future value", "150000"), p("rate", "Discount rate %", "10"), n("years", "Years", "3")],
  [mo("Present value", "future/(1+rate/100)^years")], "PV = FV ÷ (1 + r)^n")
C("future_value", "Future Value", CAT, "Future value of a present sum.",
  "fv future value compound", [m("present", "Present value", "100000"), p("rate", "Rate %", "10"), n("years", "Years", "3")],
  [mo("Future value", "present*(1+rate/100)^years")], "FV = PV × (1 + r)^n")
C("annuity", "Annuity Calculator", CAT, "Future value of a series of equal payments.",
  "annuity future value", [m("payment", "Payment per period", "20000"), p("rate", "Rate % per period", "8"), n("periods", "Number of periods", "10")],
  [mo("Future value of annuity", "payment*((1+rate/100)^periods-1)/(rate/100)"),
   mo("Total payments", "payment*periods")], "FVA = A × ((1+r)^n − 1) ÷ r")
C("effective_annual_rate", "Effective Annual Rate", CAT, "EAR from a nominal rate and compounding frequency.",
  "ear effective annual rate nominal", [p("nominal", "Nominal rate %", "12"), FREQ],
  [pc("Effective annual rate", "((1+nominal/(100*freq))^freq-1)*100")], "EAR = (1 + r ÷ n)^n − 1")
C("nominal_interest_rate", "Nominal Interest Rate", CAT, "Nominal rate implied by an effective annual rate.",
  "nominal rate ear", [p("effective", "Effective annual rate %", "12.68"), FREQ],
  [pc("Nominal rate", "((1+effective/100)^(1/freq)-1)*freq*100")], "Nominal = n × ((1 + EAR)^(1/n) − 1)")
C("discounted_cash_flow", "Discounted Cash Flow", CAT, "Present value of three future cash flows.",
  "dcf discounted cash flow", [p("rate", "Discount rate %", "10"), m("cf1", "Year 1 cash flow", "50000"),
                               m("cf2", "Year 2 cash flow", "60000"), m("cf3", "Year 3 cash flow", "70000")],
  [mo("PV of cash flows", "cf1/(1+rate/100)+cf2/(1+rate/100)^2+cf3/(1+rate/100)^3"),
   mo("NPV (zero initial outlay)", "cf1/(1+rate/100)+cf2/(1+rate/100)^2+cf3/(1+rate/100)^3")],
  "PV = Σ CFₜ ÷ (1 + r)^t")

emit("/data/user/0/ai.antigem/files/home/AndroidProjects/ca-calculator/app/src/main/java/com/antigem/cacalculator/engine/LibraryTax.kt", "taxCalculators")

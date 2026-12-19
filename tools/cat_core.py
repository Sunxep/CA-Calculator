"""Core, commercial, partnership, company and depreciation calculators."""
from emit import (CALCS, C, F, m, n, p, s, t, D, mo, nu, pc, ra, dt, emit)

# ---------------- A. Basic Mathematics ----------------
CAT = "Basic Mathematics"
C("addition", "Addition", CAT, "Add up to four numbers instantly.",
  "sum add plus", [n("a", "First number"), n("b", "Second number"), n("c", "Third number"), n("d", "Fourth number")],
  [nu("Sum", "sum(a,b,c,d)")], "Sum = a + b + c + d", home=True)
C("subtraction", "Subtraction", CAT, "Find the difference between two numbers.",
  "minus subtract difference", [n("a", "From"), n("b", "Subtract")], [nu("Difference", "a-b")], "Difference = a − b", home=True)
C("multiplication", "Multiplication", CAT, "Multiply numbers with decimal accuracy.",
  "product times multiply", [n("a", "First number"), n("b", "Second number")], [nu("Product", "a*b")], "Product = a × b")
C("division", "Division", CAT, "Divide one number by another with zero-denominator checks.",
  "divide quotient", [n("a", "Dividend"), n("b", "Divisor", "1")],
  [nu("Quotient", "a/b"), nu("Remainder", "a - floor(a/b)*b")], "Quotient = a ÷ b")
C("percentage", "Percentage Calculator", CAT, "Find a percentage of any amount.",
  "percent of amount pct", [m("amount", "Amount", "1000"), p("rate", "Percentage", "18")],
  [mo("Percentage amount", "partpct(amount,rate)"), mo("Amount + percentage", "amount+partpct(amount,rate)"),
   mo("Amount − percentage", "amount-partpct(amount,rate)")],
  "Part = Amount × Rate ÷ 100", home=True,
  steps=["Part = {{amount}} × {{rate}} ÷ 100 = {{n:partpct(amount,rate)}}",
         "Amount + part = {{n:amount+partpct(amount,rate)}}",
         "Amount − part = {{n:amount-partpct(amount,rate)}}"])
C("percentage_increase", "Percentage Increase", CAT, "Increase a value by a given percent.",
  "increase hike markup percent", [m("base", "Original value", "1000"), p("rate", "Increase %", "10")],
  [mo("Increased value", "base*(1+rate/100)"), mo("Increase amount", "partpct(base,rate)")],
  "New = Original × (1 + Rate ÷ 100)")
C("percentage_decrease", "Percentage Decrease", CAT, "Decrease a value by a given percent.",
  "decrease discount reduction percent", [m("base", "Original value", "1000"), p("rate", "Decrease %", "10")],
  [mo("Decreased value", "base*(1-rate/100)"), mo("Decrease amount", "partpct(base,rate)")],
  "New = Original × (1 − Rate ÷ 100)")
C("percentage_difference", "Percentage Difference", CAT, "Percentage difference between two values.",
  "difference compare percent", [n("a", "Value A", "100"), n("b", "Value B", "120")],
  [pc("Percentage difference", "abs(a-b)/((a+b)/2)*100")],
  "Difference % = |A − B| ÷ ((A + B) ÷ 2) × 100")
C("percentage_change", "Percentage Change", CAT, "Change from an old value to a new value.",
  "change growth percent", [n("old", "Old value", "100"), n("new", "New value", "120")],
  [pc("Change %", "(new-old)/old*100"), nu("Absolute change", "new-old")],
  "Change % = (New − Old) ÷ Old × 100")
C("reverse_percentage", "Reverse Percentage", CAT, "Find the original value before a percentage change.",
  "reverse percentage gross up", [m("final", "Final value", "1180"), p("rate", "Rate %", "18")],
  [mo("Original value", "basefrompct(final,rate)"), mo("Change amount", "final-basefrompct(final,rate)")],
  "Original = Final ÷ (1 + Rate ÷ 100)")
C("average", "Average Calculator", CAT, "Arithmetic mean of up to five values.",
  "mean average", [n("a", "Value 1"), n("b", "Value 2"), n("c", "Value 3"), n("d", "Value 4"), n("e", "Value 5")],
  [nu("Average", "(a+b+c+d+e)/5"), nu("Total", "sum(a,b,c,d,e)")], "Average = Sum ÷ Count", home=True)
C("weighted_average", "Weighted Average", CAT, "Average with different weights for each value.",
  "weighted mean", [n("v1", "Value 1"), n("w1", "Weight 1", "1"), n("v2", "Value 2"), n("w2", "Weight 2", "1"),
                    n("v3", "Value 3"), n("w3", "Weight 3", "1")],
  [nu("Weighted average", "(v1*w1+v2*w2+v3*w3)/(w1+w2+w3)")],
  "Weighted average = Σ(value × weight) ÷ Σ(weight)")
C("ratio", "Ratio Calculator", CAT, "Express two numbers as a ratio and share.",
  "ratio proportion share", [n("a", "First term"), n("b", "Second term", "1")],
  [ra("Ratio (a : b)", "a/b"), pc("A's share %", "a/(a+b)*100"), pc("B's share %", "b/(a+b)*100")],
  "Ratio = a : b = (a ÷ b) : 1", home=True)
C("proportion", "Proportion Calculator", CAT, "Solve a : b = c : x for the missing term.",
  "proportion solve missing", [n("a", "a", "2"), n("b", "b", "1"), n("c", "c", "3")],
  [nu("Missing term x", "b*c/a")], "a : b = c : x  →  x = b × c ÷ a")
C("fraction_calculator", "Fraction Calculator", CAT, "Add, subtract, multiply and divide fractions.",
  "fraction add subtract", [n("n1", "Numerator 1"), n("d1", "Denominator 1", "1"),
                            n("n2", "Numerator 2"), n("d2", "Denominator 2", "2"),
                            s("op", "Operation", ["Add|1", "Subtract|2", "Multiply|3", "Divide|4"])],
  [nu("Result (decimal)", "if(op==1,(n1*d2+n2*d1)/(d1*d2),if(op==2,(n1*d2-n2*d1)/(d1*d2),if(op==3,n1*n2/(d1*d2),n1*d2/(d1*n2))))"),
   nu("Numerator", "if(op==1,n1*d2+n2*d1,if(op==2,n1*d2-n2*d1,if(op==3,n1*n2,n1*d2)))"),
   nu("Denominator", "if(op<3,d1*d2,if(op==3,d1*d2,d1*n2))")],
  "Result = (n₁d₂ ± n₂d₁) ÷ d₁d₂ for addition/subtraction")
C("decimal_conversion", "Decimal Conversion", CAT, "Convert a fraction to decimal and percentage.",
  "fraction decimal convert", [n("num", "Numerator", "3"), n("den", "Denominator", "4", "1")],
  [nu("Decimal", "num/den"), pc("Percentage", "num/den*100")], "Decimal = Numerator ÷ Denominator")
C("square", "Square", CAT, "Square any number.", "square power 2",
  [n("a", "Number")], [nu("Square", "a^2")], "Square = a²")
C("square_root", "Square Root", CAT, "Find the principal square root.", "sqrt root",
  [n("a", "Number", "144")], [nu("Square root", "sqrt(a)")], "√a")
C("rounding", "Rounding", CAT, "Round a number to a chosen number of decimals.", "round decimals",
  [n("a", "Number", "1234.5678"), n("places", "Decimal places", "2")],
  [nu("Rounded value", "round(a,places)")], "Rounded = round(Number, Decimal places)")
C("reciprocal", "Reciprocal", CAT, "Find the multiplicative inverse of a number.", "inverse reciprocal",
  [n("a", "Number", "4")], [nu("Reciprocal", "1/a")], "Reciprocal = 1 ÷ a")
C("powers", "Powers & Exponents", CAT, "Raise a base to any whole-number exponent.", "exponent power",
  [n("base", "Base", "2"), n("exp", "Exponent", "10")], [nu("Result", "pow(base,exp)")], "Result = base^exponent")
C("number_conversion", "Number Conversion", CAT, "Convert a decimal number to binary or octal digits.",
  "binary octal base convert", [n("value", "Decimal number", "42"),
                                s("base", "Target base", ["Binary (base 2)|2", "Octal (base 8)|8", "Decimal|10"])],
  [nu("Converted digits", "tobase(value,base)")], "Repeated division by the target base",
  note="Digits are displayed as a decimal numeral (e.g. 101010 = binary 42).")
C("unit_conversion", "Unit Conversion", CAT, "Convert between common units using a factor table.",
  "units km miles kg pound convert",
  [n("value", "Value", "10"),
   s("from", "From unit", ["Kilometre|1000", "Metre|1", "Centimetre|0.01", "Mile|1609.344", "Yard|0.9144", "Foot|0.3048",
                           "Kilogram|1000", "Gram|1", "Pound|453.59237", "Ounce|28.349523125"]),
   s("to", "To unit", ["Metre|1", "Kilometre|1000", "Centimetre|0.01", "Mile|1609.344", "Foot|0.3048",
                       "Gram|1", "Kilogram|1000", "Pound|453.59237", "Ounce|28.349523125"])],
  [nu("Converted value", "value*from/to")], "Result = Value × From-factor ÷ To-factor",
  note="Length uses metres as the base; mass uses grams. Convert within one group at a time.")

# ---------------- B. Commercial Mathematics ----------------
CAT = "Commercial Mathematics"
cp_sp = [m("cp", "Cost Price", "1000"), m("sp", "Selling Price", "1250")]
C("cost_price", "Cost Price", CAT, "Find cost price from selling price and profit or loss percent.",
  "cp cost price reverse", [m("sp", "Selling Price", "1250"), p("rate", "Profit % (negative for loss)", "25")],
  [mo("Cost Price", "sp/(1+rate/100)")], "CP = SP ÷ (1 + Profit % ÷ 100)")
C("selling_price", "Selling Price", CAT, "Find selling price from cost price and profit or loss percent.",
  "sp selling price", [m("cp", "Cost Price", "1000"), p("rate", "Profit % (negative for loss)", "25")],
  [mo("Selling Price", "cp*(1+rate/100)")], "SP = CP × (1 + Profit % ÷ 100)")
C("profit_loss", "Profit & Loss", CAT, "Profit or loss with percentage from cost and selling price.",
  "profit loss cp sp", cp_sp,
  [mo("Profit", "sp-cp"), mo("Loss", "max(0,cp-sp)"), pc("Profit %", "(sp-cp)/cp*100"), pc("Loss %", "max(0,cp-sp)/cp*100")],
  "Profit = SP − CP · Profit % = Profit ÷ CP × 100", home=True,
  steps=["Cost Price = {{m:cp}}", "Selling Price = {{m:sp}}",
         "Profit = SP − CP = {{m:sp-cp}}", "Profit % = Profit ÷ CP × 100 = {{p:(sp-cp)/cp*100}}"],
  note="A negative profit means a loss; the loss line shows the absolute amount.")
C("profit_percentage", "Profit Percentage", CAT, "Calculate profit percent from CP and SP.",
  "profit percent margin", cp_sp, [pc("Profit %", "(sp-cp)/cp*100")], "Profit % = (SP − CP) ÷ CP × 100")
C("loss_percentage", "Loss Percentage", CAT, "Calculate loss percent from CP and SP.",
  "loss percent", cp_sp, [pc("Loss %", "max(0,cp-sp)/cp*100")], "Loss % = (CP − SP) ÷ CP × 100")
C("marked_price", "Marked Price", CAT, "Find marked price from selling price and discount percent.",
  "mp marked price list price", [m("sp", "Selling Price", "950"), p("discount", "Discount %", "5")],
  [mo("Marked Price", "sp/(1-discount/100)")], "MP = SP ÷ (1 − Discount % ÷ 100)")
C("discount", "Discount Calculator", CAT, "Discount amount and net price from marked price.",
  "discount net price", [m("mp", "Marked Price", "1000"), p("rate", "Discount %", "10")],
  [mo("Discount amount", "partpct(mp,rate)"), mo("Net selling price", "mp-partpct(mp,rate)")],
  "Discount = MP × Rate ÷ 100 · Net price = MP − Discount", home=True)
C("discount_percentage", "Discount Percentage", CAT, "Discount percent from marked and selling price.",
  "discount percent", [m("mp", "Marked Price", "1000"), m("sp", "Selling Price", "900")],
  [pc("Discount %", "(mp-sp)/mp*100")], "Discount % = (MP − SP) ÷ MP × 100")
C("successive_discounts", "Successive Discounts", CAT, "Two or three successive discounts on a marked price.",
  "successive discount chain", [m("mp", "Marked Price", "1000"), p("d1", "First discount %", "10"),
                                p("d2", "Second discount %", "5"), p("d3", "Third discount %", "0")],
  [mo("Net price", "mp*(1-d1/100)*(1-d2/100)*(1-d3/100)"),
   pc("Effective discount %", "(1-(1-d1/100)*(1-d2/100)*(1-d3/100))*100")],
  "Net = MP × (1−d₁/100) × (1−d₂/100) × (1−d₃/100)")
C("trade_discount", "Trade Discount", CAT, "Trade discount and net invoice value.",
  "trade discount wholesale", [m("list", "List price", "1000"), p("rate", "Trade discount %", "10")],
  [mo("Trade discount", "partpct(list,rate)"), mo("Net value", "list-partpct(list,rate)")],
  "Trade discount = List price × Rate ÷ 100")
C("cash_discount", "Cash Discount", CAT, "Cash discount for early payment and net amount payable.",
  "cash discount early payment", [m("invoice", "Invoice amount", "10000"), p("rate", "Cash discount %", "2"),
                                  n("days", "Discount period (days)", "10")],
  [mo("Cash discount", "partpct(invoice,rate)"), mo("Net payment", "invoice-partpct(invoice,rate)")],
  "Cash discount = Invoice × Rate ÷ 100",
  note="Confirm the credit terms in your invoice before applying the discount.")
C("net_selling_price", "Net Selling Price", CAT, "Selling price after discount and GST.",
  "net sp gst discount", [m("mp", "Marked Price", "1000"), p("discount", "Discount %", "10"), p("gst", "GST %", "18")],
  [mo("Taxable value", "mp-partpct(mp,discount)"), mo("GST", "partpct(mp-partpct(mp,discount),gst)"),
   mo("Net selling price", "(mp-partpct(mp,discount))*(1+gst/100)")],
  "Taxable = MP − Discount · Net = Taxable × (1 + GST ÷ 100)")
C("markup", "Markup Calculator", CAT, "Selling price using markup on cost, with implied margin.",
  "markup cost margin", [m("cost", "Cost price", "1000"), p("rate", "Markup % on cost", "25")],
  [mo("Selling price", "cost*(1+rate/100)"), pc("Implied margin %", "partpct(cost,rate)/(cost+partpct(cost,rate))*100")],
  "SP = Cost × (1 + Markup % ÷ 100) · Margin % = Markup amount ÷ SP × 100",
  note="Markup is on cost; margin is on selling price. They are different numbers.")
C("margin", "Margin Calculator", CAT, "Selling price for a target gross margin on sales.",
  "margin gross sales", [m("cost", "Cost price", "750"), p("rate", "Margin % on sales", "25")],
  [mo("Selling price", "cost/(1-rate/100)"), pc("Implied markup %", "(cost/(1-rate/100)-cost)/cost*100")],
  "SP = Cost ÷ (1 − Margin % ÷ 100)")
C("commission", "Commission", CAT, "Commission on sales with optional tiered bonus.",
  "commission agent sales", [m("sales", "Sales value", "50000"), p("rate", "Commission %", "2")],
  [mo("Commission", "partpct(sales,rate)"), mo("Net receipt", "sales-partpct(sales,rate)")],
  "Commission = Sales × Rate ÷ 100")
C("brokerage", "Brokerage", CAT, "Brokerage on a transaction and net amount.",
  "brokerage broker", [m("value", "Transaction value", "100000"), p("rate", "Brokerage %", "0.5")],
  [mo("Brokerage", "partpct(value,rate)"), mo("Net amount", "value-partpct(value,rate)")],
  "Brokerage = Value × Rate ÷ 100")
C("sales_tax", "Sales Tax", CAT, "Sales tax amount and total invoice value.",
  "sales tax vat", [m("amount", "Taxable amount", "1000"), p("rate", "Tax rate %", "5")],
  [mo("Tax amount", "partpct(amount,rate)"), mo("Total", "amount*(1+rate/100)")],
  "Tax = Amount × Rate ÷ 100")
C("purchase_price", "Purchase Price", CAT, "Net purchase cost including taxes and discount.",
  "purchase price invoice gst", [m("price", "Base price", "1000"), n("qty", "Quantity", "10"),
                                 p("discount", "Discount %", "0"), p("tax", "GST %", "18")],
  [mo("Taxable value", "price*qty*(1-discount/100)"), mo("Tax", "price*qty*(1-discount/100)*tax/100"),
   mo("Total purchase price", "price*qty*(1-discount/100)*(1+tax/100)")],
  "Total = Price × Qty × (1−Discount%) × (1+Tax%)")
C("selling_price_target_profit", "Selling Price for Target Profit", CAT, "Price needed for a target profit on cost.",
  "target profit price", [m("cp", "Cost price", "800"), p("profit", "Target profit % on cost", "25")],
  [mo("Selling price", "cp*(1+profit/100)")], "SP = CP × (1 + Target profit % ÷ 100)")
C("selling_price_target_margin", "Selling Price for Target Margin", CAT, "Price needed for a target margin on sales.",
  "target margin price", [m("cp", "Cost price", "750"), p("margin", "Target margin % on sales", "25")],
  [mo("Selling price", "cp/(1-margin/100)")], "SP = CP ÷ (1 − Target margin % ÷ 100)")

# ---------------- C. Partnership Accounting ----------------
CAT = "Partnership Accounting"
C("profit_sharing_ratio", "Profit-Sharing Ratio", CAT, "Divide profit among partners in a given ratio.",
  "profit sharing ratio partners", [m("profit", "Profit to distribute", "120000"), n("a", "Partner A share", "2"),
                                    n("b", "Partner B share", "1"), n("c", "Partner C share", "0")],
  [mo("A's share", "profit*a/(a+b+c)"), mo("B's share", "profit*b/(a+b+c)"), mo("C's share", "profit*c/(a+b+c)"),
   pc("A's %", "a/(a+b+c)*100"), pc("B's %", "b/(a+b+c)*100")],
  "Share = Total profit × Partner ratio ÷ Sum of ratios")
C("new_profit_sharing_ratio", "New Profit-Sharing Ratio", CAT, "New ratios after admitting a partner for a share.",
  "new ratio admission partner", [n("a", "Old share A", "3"), n("b", "Old share B", "2"),
                                  p("incoming", "Incoming partner share %", "20"),
                                  s("mode", "Acquired from", ["Equally|1", "From A only|2", "From B only|3"])],
  [pc("A's new share %", "(a/(a+b))*(1-incoming/100)*100 - if(mode==2,incoming,0)"),
   pc("B's new share %", "(b/(a+b))*(1-incoming/100)*100 - if(mode==3,incoming,0)"),
   pc("Incoming share %", "incoming")],
  "Old shares are scaled to (1 − new share), then the acquired share is deducted.",
  note="For acquisition from a single partner, that partner bears the entire incoming share.")
C("sacrificing_ratio", "Sacrificing Ratio", CAT, "Sacrifice made by old partners on admission.",
  "sacrifice ratio old new", [n("oa", "Old share A %", "60"), n("ob", "Old share B %", "40"),
                              n("na", "New share A %", "50"), n("nb", "New share B %", "30")],
  [pc("A's sacrifice", "oa-na"), pc("B's sacrifice", "ob-nb"), pc("Incoming share", "100-na-nb")],
  "Sacrifice = Old share − New share")
C("gaining_ratio", "Gaining Ratio", CAT, "Gain in share on retirement or death of a partner.",
  "gain ratio retirement", [n("oa", "Old share A %", "50"), n("ob", "Old share B %", "50"),
                            n("na", "New share A %", "60"), n("nb", "New share B %", "40")],
  [pc("A's gain", "na-oa"), pc("B's gain", "nb-ob")], "Gain = New share − Old share")
C("interest_on_capital", "Interest on Capital", CAT, "Interest on partner capital for a period.",
  "interest capital partner", [m("capital", "Capital", "500000"), p("rate", "Rate % p.a.", "10"), n("months", "Months", "12")],
  [mo("Interest", "capital*rate/100*months/12")], "Interest = Capital × Rate × Months ÷ 1200", home=True)
C("interest_on_drawings", "Interest on Drawings", CAT, "Interest charged on drawings with average period.",
  "interest drawings partner", [m("drawings", "Total drawings", "120000"), p("rate", "Rate % p.a.", "10"),
                                n("months", "Average period (months)", "6")],
  [mo("Interest", "drawings*rate/100*months/12")], "Interest = Drawings × Rate × Average months ÷ 1200")
C("average_period_drawings", "Average Period for Drawings", CAT, "Average period when drawings are made evenly.",
  "drawings average period", [n("months", "Number of months", "12"),
                              s("timing", "Drawings made", ["Middle of each month|1", "Beginning of each month|2", "End of each month|3"])],
  [nu("Average period (months)", "if(timing==1,(months+1)/2,if(timing==2,(months+2)/2,(months-1)/2))")],
  "Middle: (n+1)/2 · Beginning: (n+2)/2 · End: (n−1)/2")
C("partner_salary", "Partner Salary & Remuneration", CAT, "Salary or remuneration for a part-year period.",
  "partner salary remuneration", [m("annual", "Annual salary", "240000"), n("months", "Months in period", "12")],
  [mo("Salary for period", "annual*months/12")], "Salary = Annual salary × Months ÷ 12")
C("partner_commission", "Partner Commission", CAT, "Commission on net profit before or after commission.",
  "partner commission profit", [m("profit", "Net profit before commission", "500000"), p("rate", "Commission %", "10"),
                                s("basis", "Basis", ["Before commission|1", "After commission|2"])],
  [mo("Commission", "if(basis==1,partpct(profit,rate),profit*rate/(100+rate))")],
  "Before: Profit × Rate% · After: Profit × Rate ÷ (100 + Rate)")
C("profit_distribution", "Profit Distribution", CAT, "Distribute profit among any number of partners.",
  "distribution profit partners", [m("profit", "Profit", "240000"), n("a", "A ratio", "2"), n("b", "B ratio", "1"),
                                   n("c", "C ratio", "1")],
  [mo("A", "profit*a/(a+b+c)"), mo("B", "profit*b/(a+b+c)"), mo("C", "profit*c/(a+b+c)")],
  "Share = Profit × Individual ratio ÷ Total ratio")
C("guaranteed_profit", "Guaranteed Profit", CAT, "Guaranteed minimum profit and deficiency borne by others.",
  "guarantee deficiency partner", [m("profit", "Total profit", "100000"), n("sa", "A share ratio", "1"), n("sb", "B share ratio", "3"),
                                   m("guarantee", "Guaranteed to A", "40000")],
  [mo("A's calculated share", "profit*sa/(sa+sb)"), mo("Deficiency", "max(0,guarantee-profit*sa/(sa+sb))"),
   mo("A gets", "max(guarantee,profit*sa/(sa+sb))"), mo("B gets", "profit-max(guarantee,profit*sa/(sa+sb))")],
  "Deficiency = Guarantee − Calculated share (if positive)")
C("deficiency", "Deficiency Calculation", CAT, "Shortfall between guaranteed and actual share.",
  "deficiency guarantee", [m("guaranteed", "Guaranteed amount", "50000"), m("actual", "Actual share", "40000")],
  [mo("Deficiency", "max(0,guaranteed-actual)")], "Deficiency = Guaranteed − Actual (if positive)")
C("goodwill_average_profit", "Goodwill — Average Profit Method", CAT, "Goodwill as average profit × years of purchase.",
  "goodwill average profit", [m("p1", "Year 1 profit", "100000"), m("p2", "Year 2 profit", "120000"),
                              m("p3", "Year 3 profit", "140000"), n("years", "Years of purchase", "3")],
  [mo("Average profit", "(p1+p2+p3)/3"), mo("Goodwill", "(p1+p2+p3)/3*years")],
  "Goodwill = Average profit × Years of purchase")
C("goodwill_weighted_average", "Goodwill — Weighted Average Profit", CAT, "Weighted average profit method for goodwill.",
  "goodwill weighted profit", [m("p1", "Year 1 profit", "100000"), m("p2", "Year 2 profit", "120000"),
                               m("p3", "Year 3 profit", "140000"), n("years", "Years of purchase", "3")],
  [mo("Weighted average profit", "(p1*1+p2*2+p3*3)/6"), mo("Goodwill", "(p1*1+p2*2+p3*3)/6*years")],
  "Weighted average = Σ(profit × weight) ÷ Σ(weights), weights 1, 2, 3")
C("goodwill_super_profit", "Goodwill — Super Profit Method", CAT, "Goodwill based on super profit.",
  "goodwill super profit", [m("avg", "Average profit", "200000"), m("capital", "Capital employed", "1000000"),
                            p("normal", "Normal rate %", "10"), n("years", "Years of purchase", "3")],
  [mo("Normal profit", "partpct(capital,normal)"), mo("Super profit", "avg-partpct(capital,normal)"),
   mo("Goodwill", "max(0,avg-partpct(capital,normal))*years")],
  "Super profit = Average profit − Normal profit · Goodwill = Super profit × Years")
C("goodwill_capitalization", "Goodwill — Capitalisation Method", CAT, "Goodwill by capitalising average profit.",
  "goodwill capitalisation", [m("avg", "Average profit", "200000"), p("normal", "Normal rate %", "10"),
                              m("capital", "Actual capital", "1500000")],
  [mo("Capitalised value", "avg*100/normal"), mo("Goodwill", "avg*100/normal-capital")],
  "Goodwill = Average profit × 100 ÷ Normal rate − Capital")
C("hidden_goodwill", "Hidden Goodwill", CAT, "Goodwill implied by net assets on admission.",
  "hidden goodwill net assets", [m("assets", "Net assets taken over", "2000000"),
                                 m("liabilities", "Outside liabilities", "200000"),
                                 m("capital", "Existing partners' capital", "1500000")],
  [mo("Net worth", "assets-liabilities"), mo("Hidden goodwill", "max(0,assets-liabilities-capital)")],
  "Hidden goodwill = Net assets − Capital of existing partners")
C("revaluation_assets", "Revaluation of Assets", CAT, "Profit or loss on revaluation of an asset.",
  "revaluation asset increase decrease", [m("old", "Book value", "100000"), m("new", "Revalued amount", "120000")],
  [mo("Gain", "max(0,new-old)"), mo("Loss", "max(0,old-new)"), mo("Net effect", "new-old")],
  "Revaluation effect = New value − Book value")
C("revaluation_liabilities", "Revaluation of Liabilities", CAT, "Effect of revaluing a liability.",
  "revaluation liability", [m("old", "Book liability", "50000"), m("new", "Revalued liability", "60000")],
  [mo("Loss", "max(0,new-old)"), mo("Gain", "max(0,old-new)")],
  "Increase in liability is a loss; decrease is a gain")
C("revaluation_distribution", "Revaluation Profit/Loss Distribution", CAT, "Share revaluation profit or loss among partners.",
  "revaluation distribution partners", [m("amount", "Net revaluation profit (loss if negative)", "60000"),
                                        n("a", "A ratio", "2"), n("b", "B ratio", "1")],
  [mo("A's share", "amount*a/(a+b)"), mo("B's share", "amount*b/(a+b)")],
  "Share = Amount × Partner ratio ÷ Total ratio")
C("capital_adjustment", "Partner Capital Adjustment", CAT, "Amount to bring in or withdraw to align capital.",
  "capital adjustment partner", [m("required", "Required capital", "500000"), m("existing", "Existing capital", "400000")],
  [mo("Bring in", "max(0,required-existing)"), mo("Withdraw", "max(0,existing-required)")],
  "Adjustment = Required capital − Existing capital")
C("fixed_capital_method", "Fixed Capital Method", CAT, "Closing capital under the fixed capital method.",
  "fixed capital method", [m("opening", "Opening capital", "500000"), m("additional", "Additional capital", "100000"),
                           m("drawings", "Drawings", "60000"), m("profit", "Share of profit", "120000")],
  [mo("Closing capital", "opening+additional+profit-drawings")],
  "Closing = Opening + Additional + Profit − Drawings",
  note="In the fixed method, drawings and profit are kept in a separate current account.")
C("fluctuating_capital_method", "Fluctuating Capital Method", CAT, "Closing capital under the fluctuating capital method.",
  "fluctuating capital method", [m("opening", "Opening capital", "500000"), m("additional", "Additional capital", "100000"),
                                 m("drawings", "Drawings", "60000"), m("profit", "Share of profit", "120000"),
                                 m("interest", "Interest on capital", "50000")],
  [mo("Closing capital", "opening+additional+profit+interest-drawings")],
  "Closing = Opening + Additional + Profit + Interest − Drawings",
  note="In the fluctuating method all transactions are recorded in one capital account.")
C("admission_of_partner", "Admission of Partner", CAT, "Capital and premium on admission of a new partner.",
  "admission partner premium", [m("oldcapital", "Old partners' capital", "800000"), m("newcapital", "New partner capital", "400000"),
                                m("premium", "Goodwill premium brought in", "150000"), p("share", "New partner share %", "25")],
  [mo("Total capital", "oldcapital+newcapital"), mo("Premium shared by old partners", "premium"),
   mo("New partner share of profit", "max(0,oldcapital+newcapital)*share/100")],
  "Total capital = Old capital + New capital · Premium credited to old partners in sacrificing ratio")
C("retirement_of_partner", "Retirement of Partner", CAT, "Amount payable to a retiring partner.",
  "retirement partner settlement", [m("capital", "Retiring partner capital", "500000"),
                                    m("goodwill", "Share of goodwill", "100000"),
                                    m("revaluation", "Share of revaluation profit", "50000"),
                                    m("drawings", "Drawings", "30000")],
  [mo("Amount payable", "capital+goodwill+revaluation-drawings")],
  "Payable = Capital + Goodwill + Revaluation share − Drawings")
C("death_of_partner", "Death of Partner", CAT, "Amount payable to a deceased partner's estate.",
  "death partner executor", [m("capital", "Capital", "500000"), m("interest", "Interest on capital", "25000"),
                             m("salary", "Salary", "40000"), m("profit", "Share of profit", "60000"),
                             m("goodwill", "Share of goodwill", "100000"), m("drawings", "Drawings", "20000")],
  [mo("Amount payable", "capital+interest+salary+profit+goodwill-drawings")],
  "Payable = Capital + Interest + Salary + Profit + Goodwill − Drawings")
C("executors_account", "Executor's Account", CAT, "Interest on deferred payment to an executor.",
  "executor account interest instalment", [m("due", "Amount due", "600000"), p("rate", "Interest % p.a.", "9"),
                                           n("months", "Deferred period (months)", "6")],
  [mo("Interest", "due*rate/100*months/12"), mo("Total payable", "due+due*rate/100*months/12")],
  "Interest = Amount due × Rate × Months ÷ 1200")
C("joint_life_policy", "Joint Life Policy", CAT, "Share of joint life policy amount among partners.",
  "joint life policy surrender", [m("policy", "Policy amount", "500000"), n("partners", "Number of partners", "3"),
                                  p("share", "Partner's share %", "33.33")],
  [mo("Partner's share", "partpct(policy,share)"), mo("Equal share", "policy/partners")],
  "Share = Policy amount × Partner share ÷ 100")
C("dissolution_settlement", "Dissolution Settlement", CAT, "Cash available for partners after realisation.",
  "dissolution settlement realisation", [m("assets", "Assets realised", "1200000"), m("creditors", "Creditors paid", "300000"),
                                         m("expenses", "Realisation expenses", "50000"), m("capital", "Total partners' capital", "1000000")],
  [mo("Net realised", "assets-creditors-expenses"), mo("Loss on realisation", "capital-(assets-creditors-expenses)"),
   mo("Cash per partner (equal)", "(assets-creditors-expenses)/2")],
  "Net realised = Assets − Creditors − Expenses")

# ---------------- D. Company Accounts ----------------
CAT = "Company Accounts"
C("share_application_money", "Share Application Money", CAT, "Money received on share applications.",
  "application money shares", [n("shares", "Shares applied", "10000"), m("per_share", "Application money per share", "10")],
  [mo("Application money", "shares*per_share")], "Application money = Shares × Amount per share")
C("share_allotment_money", "Share Allotment Money", CAT, "Allotment money due on shares.",
  "allotment money", [n("shares", "Shares allotted", "8000"), m("per_share", "Allotment per share", "20")],
  [mo("Allotment money", "shares*per_share")], "Allotment = Shares allotted × Amount per share")
C("share_call_money", "Share Call Money", CAT, "Amount due on a call made by the company.",
  "call money shares", [n("shares", "Shares", "9000"), m("per_share", "Call per share", "30")],
  [mo("Call money", "shares*per_share")], "Call money = Shares × Call per share")
C("oversubscription", "Oversubscription", CAT, "Excess applications and oversubscription ratio.",
  "oversubscription shares", [n("issued", "Shares issued", "10000"), n("applied", "Shares applied", "15000")],
  [nu("Excess applications", "max(0,applied-issued)"), ra("Oversubscription ratio", "applied/issued")],
  "Excess = Applied − Issued")
C("undersubscription", "Undersubscription", CAT, "Shortfall in share subscriptions.",
  "undersubscription shares", [n("issued", "Shares issued", "10000"), n("applied", "Shares applied", "7000")],
  [nu("Shortfall", "max(0,issued-applied)"), pc("Subscription %", "applied/issued*100")],
  "Shortfall = Issued − Applied")
C("prorata_allotment", "Pro-rata Allotment", CAT, "Shares allotted to an applicant on proportionate basis.",
  "pro rata allotment", [n("issued", "Shares offered", "10000"), n("total_applied", "Total shares applied", "15000"),
                         n("my_applied", "Shares applied by investor", "1500")],
  [nu("Shares allotted", "my_applied*issued/total_applied"), nu("Excess application", "my_applied-my_applied*issued/total_applied")],
  "Allotted = Shares applied by investor × Shares issued ÷ Total shares applied")
C("calls_in_arrears", "Calls in Arrears", CAT, "Unpaid call money from shareholders.",
  "calls arrears unpaid", [n("shares", "Shares", "1000"), m("per_share", "Call per share", "50"), m("received", "Amount received", "45000")],
  [mo("Calls in arrears", "shares*per_share-received")], "Arrears = Shares × Call per share − Amount received")
C("calls_in_advance", "Calls in Advance", CAT, "Call money received in advance.",
  "calls advance", [n("shares", "Shares", "500"), m("per_share", "Advance per share", "20")],
  [mo("Calls in advance", "shares*per_share")], "Advance = Shares × Amount per share")
C("share_forfeiture", "Share Forfeiture", CAT, "Amount forfeited and loss on forfeited shares.",
  "forfeiture shares", [n("shares", "Shares forfeited", "100"), m("called", "Called-up per share", "100"),
                        m("paid", "Amount paid per share", "70")],
  [mo("Forfeited amount", "shares*paid"), mo("Unpaid (loss on reissue potential)", "shares*(called-paid)")],
  "Forfeited = Shares × Amount paid · Unpaid = Shares × (Called-up − Paid)")
C("reissue_forfeited", "Reissue of Forfeited Shares", CAT, "Capital reserve on reissue of forfeited shares.",
  "reissue forfeited capital reserve", [m("forfeited", "Forfeited amount", "7000"), n("shares", "Shares reissued", "100"),
                                        m("discount", "Discount per share", "20")],
  [mo("Discount on reissue", "shares*discount"), mo("Capital reserve", "forfeited-shares*discount")],
  "Capital reserve = Forfeited amount − Discount on reissue")
C("capital_reserve", "Capital Reserve", CAT, "Capital reserve from reissue and other gains.",
  "capital reserve", [m("forfeiture", "Forfeiture credit", "7000"), m("reissue_gain", "Gain on reissue", "3000"),
                      m("other", "Other capital gains", "0")],
  [mo("Capital reserve", "forfeiture+reissue_gain+other")], "Capital reserve = Sum of capital gains")
C("securities_premium", "Securities Premium", CAT, "Premium collected on issue of shares.",
  "securities premium share", [n("shares", "Shares", "10000"), m("premium", "Premium per share", "20")],
  [mo("Securities premium", "shares*premium")], "Premium = Shares × Premium per share")
C("share_issue_par", "Share Issue at Par", CAT, "Proceeds from shares issued at par.",
  "issue par shares", [n("shares", "Shares", "10000"), m("face", "Face value per share", "10")],
  [mo("Issue proceeds", "shares*face")], "Proceeds = Shares × Face value")
C("share_issue_premium", "Share Issue at Premium", CAT, "Proceeds from shares issued at a premium.",
  "issue premium shares", [n("shares", "Shares", "10000"), m("face", "Face value", "10"), m("premium", "Premium per share", "5")],
  [mo("Share capital", "shares*face"), mo("Securities premium", "shares*premium"), mo("Total proceeds", "shares*(face+premium)")],
  "Total = Shares × (Face value + Premium)")
C("issue_discount", "Issue of Shares at Discount", CAT, "Discount on issue where legally permitted.",
  "issue discount shares", [n("shares", "Shares", "1000"), m("face", "Face value", "100"), p("discount", "Discount %", "5")],
  [mo("Discount amount", "shares*face*discount/100"), mo("Net proceeds", "shares*face*(1-discount/100)")],
  "Discount = Shares × Face value × Discount %",
  note="Issue of shares at a discount is restricted under company law in many jurisdictions — verify legality.")
C("esop", "Employee Stock Option Value", CAT, "Intrinsic value of stock options granted to employees.",
  "esop stock option employee", [n("options", "Number of options", "1000"), m("exercise", "Exercise price", "100"),
                                 m("market", "Market price", "150")],
  [mo("Gain per option", "max(0,market-exercise)"), mo("Total intrinsic value", "options*max(0,market-exercise)")],
  "Intrinsic value = Options × max(0, Market price − Exercise price)")
C("debenture_par", "Debentures at Par", CAT, "Value of debentures issued at par.",
  "debenture par", [n("count", "Number of debentures", "1000"), m("face", "Face value each", "100")],
  [mo("Total value", "count*face")], "Value = Number × Face value")
C("debenture_premium", "Debentures at Premium", CAT, "Proceeds from debentures issued at a premium.",
  "debenture premium", [n("count", "Number of debentures", "1000"), m("face", "Face value", "100"), p("premium", "Premium %", "5")],
  [mo("Total proceeds", "count*face*(1+premium/100)")], "Proceeds = Number × Face value × (1 + Premium %)")
C("debenture_discount", "Debentures at Discount", CAT, "Proceeds from debentures issued at a discount.",
  "debenture discount", [n("count", "Number of debentures", "1000"), m("face", "Face value", "100"), p("discount", "Discount %", "5")],
  [mo("Total proceeds", "count*face*(1-discount/100)")], "Proceeds = Number × Face value × (1 − Discount %)")
C("debenture_interest", "Debenture Interest", CAT, "Interest payable on debentures.",
  "debenture interest rate", [m("amount", "Debenture amount", "100000"), p("rate", "Interest % p.a.", "10"), n("months", "Months", "12")],
  [mo("Interest", "amount*rate/100*months/12")], "Interest = Amount × Rate × Months ÷ 1200")
C("interest_accrued", "Interest Accrued", CAT, "Interest accrued over a number of days.",
  "accrued interest days", [m("amount", "Principal", "100000"), p("rate", "Rate % p.a.", "10"), n("days", "Days", "90")],
  [mo("Accrued interest", "amount*rate/100*days/365")], "Accrued = Principal × Rate × Days ÷ 36500")
C("premium_redemption", "Premium on Redemption", CAT, "Premium payable on redemption of debentures.",
  "redemption premium debenture", [m("face", "Face value", "1000000"), p("premium", "Premium %", "5")],
  [mo("Premium", "partpct(face,premium)"), mo("Total payable", "face+partpct(face,premium)")],
  "Premium = Face value × Premium % · Total = Face + Premium")
C("discount_on_issue", "Discount on Issue of Debentures", CAT, "Discount amount on debenture issue.",
  "discount debenture issue", [m("face", "Face value", "500000"), p("discount", "Discount %", "5")],
  [mo("Discount", "partpct(face,discount)"), mo("Issue price", "face-partpct(face,discount)")],
  "Discount = Face value × Discount %")
C("loss_on_issue", "Loss on Issue of Debentures", CAT, "Loss from discount plus premium on redemption.",
  "loss issue debenture", [m("face", "Face value", "1000000"), p("discount", "Discount on issue %", "5"),
                           p("premium", "Premium on redemption %", "5")],
  [mo("Discount", "partpct(face,discount)"), mo("Premium", "partpct(face,premium)"),
   mo("Total loss", "partpct(face,discount)+partpct(face,premium)")],
  "Loss = Discount on issue + Premium on redemption")
C("redemption_debentures", "Redemption of Debentures", CAT, "Amount outstanding and payable on redemption.",
  "redemption debentures", [m("face", "Total face value", "1000000"), m("redeemed", "Already redeemed", "400000"),
                            p("premium", "Premium %", "5")],
  [mo("Outstanding", "face-redeemed"), mo("Premium", "partpct(face-redeemed,premium)"),
   mo("Total payable", "(face-redeemed)*(1+premium/100)")],
  "Payable = Outstanding × (1 + Premium %)")
C("redemption_installments", "Redemption in Installments", CAT, "Amount per installment for debenture redemption.",
  "installment redemption", [m("face", "Face value", "1000000"), n("installments", "Number of installments", "5"),
                             p("premium", "Premium %", "5")],
  [mo("Face per installment", "face/installments"), mo("Premium per installment", "face/installments*premium/100"),
   mo("Total per installment", "face/installments*(1+premium/100)")],
  "Installment = Face value ÷ Installments × (1 + Premium %)")
C("redemption_sinking_fund", "Sinking Fund Redemption", CAT, "Annual sinking fund installment for redemption.",
  "sinking fund redemption debenture", [m("amount", "Amount to redeem", "1000000"), n("years", "Years", "5"),
                                        p("rate", "Investment rate % p.a.", "8")],
  [mo("Annual installment", "amount*(rate/100)/((1+rate/100)^years-1)")],
  "SFI = Amount × r ÷ ((1 + r)^n − 1)", note="Assumes equal year-end investments and compound interest.")
C("redemption_open_market", "Open Market Purchase", CAT, "Gain or loss on buying debentures below or above par.",
  "open market purchase debenture", [m("face", "Face value purchased", "500000"), p("price", "Purchase price % of face", "95"),
                                     p("premium", "Premium on redemption %", "0")],
  [mo("Purchase cost", "face*price/100"), mo("Redemption amount", "face*(1+premium/100)"),
   mo("Gain on purchase", "face*(1+premium/100)-face*price/100")],
  "Gain = Redemption amount − Purchase cost")

# ---------------- E. Depreciation Accounting ----------------
CAT = "Depreciation Accounting"
C("straight_line", "Straight Line Depreciation", CAT, "Equal depreciation every year on original cost.",
  "slm straight line depreciation wdv", [m("cost", "Asset cost", "500000"), m("residual", "Residual value", "50000"),
                                        n("life", "Useful life (years)", "5")],
  [mo("Annual depreciation", "(cost-residual)/life"), pc("Depreciation rate %", "(cost-residual)/life/cost*100"),
   mo("Closing book value", "cost-(cost-residual)/life")],
  "Annual depreciation = (Cost − Residual value) ÷ Useful life", home=True,
  steps=["Cost = {{m:cost}} · Residual = {{m:residual}} · Life = {{r:life}} years",
         "Depreciable amount = Cost − Residual = {{m:cost-residual}}",
         "Annual depreciation = {{m:(cost-residual)/life}}"])
C("wdv", "Written Down Value Depreciation", CAT, "Depreciation at a fixed rate on the reducing balance.",
  "wdv written down value diminishing depreciation", [m("cost", "Asset cost", "500000"), p("rate", "Depreciation rate %", "20"),
                                                      n("years", "Number of years", "3")],
  [mo("Depreciation this year", "cost*(1-rate/100)^(years-1)*rate/100"),
   mo("Closing WDV", "cost*(1-rate/100)^years"), mo("Accumulated depreciation", "cost-cost*(1-rate/100)^years")],
  "Closing WDV = Cost × (1 − Rate ÷ 100)^years")
C("diminishing_balance", "Diminishing Balance Method", CAT, "Diminishing balance depreciation with residual limit.",
  "diminishing balance depreciation", [m("cost", "Asset cost", "500000"), m("residual", "Residual value", "50000"),
                                       p("rate", "Rate % p.a.", "20"), n("years", "Years", "3")],
  [mo("Closing value", "max(residual,cost*(1-rate/100)^years)"),
   mo("Depreciation this year", "max(0,cost*(1-rate/100)^(years-1)-max(residual,cost*(1-rate/100)^years))")],
  "Closing = max(Residual, Cost × (1 − Rate)^n)")
C("units_production", "Units of Production Method", CAT, "Depreciation based on actual output.",
  "units production depreciation", [m("cost", "Asset cost", "500000"), m("residual", "Residual value", "50000"),
                                    n("total_units", "Total estimated production", "100000"), n("units", "Units this year", "20000")],
  [mo("Depreciation per unit", "(cost-residual)/total_units"), mo("Depreciation this year", "(cost-residual)/total_units*units")],
  "Depreciation = (Cost − Residual) ÷ Total units × Units produced")
C("depreciation_full_year", "Depreciation for a Full Year", CAT, "One full year of depreciation at a given rate.",
  "full year depreciation", [m("cost", "Asset cost", "100000"), p("rate", "Rate %", "10")],
  [mo("Depreciation", "partpct(cost,rate)"), mo("Closing value", "cost-partpct(cost,rate)")],
  "Depreciation = Cost × Rate ÷ 100")
C("depreciation_part_year", "Depreciation for Part of a Year", CAT, "Pro-rata depreciation for a part year.",
  "part year depreciation months", [m("cost", "Asset cost", "100000"), p("rate", "Rate % p.a.", "10"), n("months", "Months", "6")],
  [mo("Depreciation", "cost*rate/100*months/12")], "Depreciation = Cost × Rate × Months ÷ 1200")
C("accumulated_depreciation", "Accumulated Depreciation", CAT, "Total depreciation over multiple years.",
  "accumulated depreciation", [m("annual", "Annual depreciation", "50000"), n("years", "Years", "5")],
  [mo("Accumulated depreciation", "annual*years")], "Accumulated = Annual depreciation × Years")
C("book_value", "Book Value", CAT, "Asset book value after accumulated depreciation.",
  "book value asset", [m("cost", "Asset cost", "500000"), m("accumulated", "Accumulated depreciation", "150000")],
  [mo("Book value", "cost-accumulated")], "Book value = Cost − Accumulated depreciation")
C("residual_value", "Residual Value", CAT, "Residual value implied by cost, depreciation and book value.",
  "scrap value residual", [m("cost", "Asset cost", "500000"), m("accumulated", "Accumulated depreciation", "400000"),
                           m("book", "Book value", "50000")],
  [mo("Residual value", "cost-accumulated-book")], "Residual = Cost − Accumulated depreciation − Book value",
  note="Useful when the residual is the balancing figure in a disposal account.")
C("useful_life", "Useful Life", CAT, "Useful life from depreciable amount and annual charge.",
  "useful life depreciation", [m("cost", "Asset cost", "500000"), m("residual", "Residual value", "50000"),
                               m("annual", "Annual depreciation", "90000")],
  [nu("Useful life (years)", "(cost-residual)/annual")], "Life = (Cost − Residual) ÷ Annual depreciation")
C("asset_disposal_profit", "Profit on Asset Disposal", CAT, "Profit when sale proceeds exceed book value.",
  "disposal profit asset", [m("sale", "Sale proceeds", "200000"), m("book", "Book value", "150000")],
  [mo("Profit", "max(0,sale-book)")], "Profit = Sale proceeds − Book value")
C("asset_disposal_loss", "Loss on Asset Disposal", CAT, "Loss when book value exceeds sale proceeds.",
  "disposal loss asset", [m("book", "Book value", "200000"), m("sale", "Sale proceeds", "150000")],
  [mo("Loss", "max(0,book-sale)")], "Loss = Book value − Sale proceeds")
C("revised_depreciation", "Revised Depreciation", CAT, "Revised annual depreciation after an estimate change.",
  "revised depreciation change estimate", [m("book", "Current book value", "300000"), m("residual", "Revised residual", "20000"),
                                           n("life", "Remaining useful life", "4")],
  [mo("Revised annual depreciation", "(book-residual)/life")], "Revised depreciation = (Book value − Residual) ÷ Remaining life",
  note="Applied prospectively from the year of revision.")
C("change_depreciation_method", "Change in Depreciation Method", CAT, "Compare depreciation under SLM and WDV.",
  "change method slm wdv compare", [m("cost", "Asset cost", "500000"), m("residual", "Residual value", "50000"),
                                    n("life", "Useful life", "5"), p("rate", "WDV rate %", "20")],
  [mo("SLM depreciation", "(cost-residual)/life"), mo("WDV depreciation", "partpct(cost,rate)"),
   mo("Difference", "partpct(cost,rate)-(cost-residual)/life")],
  "SLM = (Cost−Residual) ÷ Life · WDV = Cost × Rate")
C("depreciation_schedule", "Depreciation Schedule", CAT, "Year-wise SLM depreciation for five years.",
  "schedule depreciation year wise", [m("cost", "Asset cost", "500000"), m("residual", "Residual value", "50000"),
                                      n("life", "Useful life", "5")],
  [mo("Year 1", "(cost-residual)/life"), mo("Year 2", "if(life>=2,(cost-residual)/life,0)"),
   mo("Year 3", "if(life>=3,(cost-residual)/life,0)"), mo("Year 4", "if(life>=4,(cost-residual)/life,0)"),
   mo("Year 5", "if(life>=5,(cost-residual)/life,0)"),
   mo("Closing after 5 years", "max(residual,cost-(cost-residual)*min(life,5)/life)")],
  "Annual charge = (Cost − Residual) ÷ Life repeated each year",
  note="For lives shorter than 5 years, later years are zero and the asset is floored at residual value.")

emit("/data/user/0/ai.antigem/files/home/AndroidProjects/ca-calculator/app/src/main/java/com/antigem/cacalculator/engine/LibraryCore.kt", "coreCalculators")

"""Cost, management, advanced financial analysis and professional utilities."""
from emit import C, m, n, p, s, t, D, mo, nu, pc, ra, dt, emit

# ---------------- L. Cost Accounting ----------------
CAT = "Cost Accounting"
C("fixed_cost", "Fixed Cost", CAT, "Total and per-unit fixed cost.", "fixed cost per unit",
  [m("total", "Total fixed cost", "200000"), n("units", "Units produced", "10000")],
  [mo("Fixed cost per unit", "total/units"), mo("Total fixed cost", "total")], "Fixed cost per unit = Total fixed cost ÷ Units")
C("variable_cost", "Variable Cost", CAT, "Variable cost for output and per unit.", "variable cost",
  [m("per_unit", "Variable cost per unit", "50"), n("units", "Units", "10000")],
  [mo("Total variable cost", "per_unit*units")], "Variable cost = Rate per unit × Units")
C("semi_variable_cost", "Semi-Variable Cost", CAT, "Split a semi-variable cost into fixed and variable parts.",
  "semi variable cost high low", [m("fixed", "Fixed element", "50000"), m("per_unit", "Variable per unit", "20"), n("units", "Units", "10000")],
  [mo("Total cost", "fixed+per_unit*units"), mo("Variable element", "per_unit*units")],
  "Total = Fixed + (Variable rate × Units)")
C("direct_cost", "Direct Cost", CAT, "Direct material and direct labour cost.", "direct cost prime",
  [m("material", "Direct material", "300000"), m("labour", "Direct labour", "200000")],
  [mo("Direct cost", "material+labour")], "Direct cost = Direct material + Direct labour")
C("indirect_cost", "Indirect Cost", CAT, "Sum of indirect costs (overheads).", "indirect overhead cost",
  [m("a", "Indirect material", "20000"), m("b", "Indirect labour", "30000"), m("c", "Other overheads", "50000")],
  [mo("Total indirect cost", "sum(a,b,c)")], "Total = Sum of indirect expenses")
C("prime_cost", "Prime Cost", CAT, "Direct material plus direct labour plus direct expenses.",
  "prime cost direct", [m("material", "Direct material", "300000"), m("labour", "Direct labour", "200000"), m("direct", "Direct expenses", "20000")],
  [mo("Prime cost", "sum(material,labour,direct)")], "Prime cost = Direct material + Direct labour + Direct expenses")
C("factory_cost", "Factory Cost", CAT, "Prime cost plus factory overheads.", "factory cost works",
  [m("prime", "Prime cost", "520000"), m("overheads", "Factory overheads", "100000"),
   m("opening", "Opening WIP", "30000"), m("closing", "Closing WIP", "40000")],
  [mo("Factory cost", "prime+overheads+opening-closing")], "Factory cost = Prime cost + Factory overheads + Opening WIP − Closing WIP")
C("production_cost", "Production Cost", CAT, "Factory cost plus administrative overheads.",
  "production cost of production", [m("factory", "Factory cost", "610000"), m("admin", "Administrative overheads", "80000")],
  [mo("Production cost", "factory+admin")], "Production cost = Factory cost + Administrative overheads")
C("cost_of_goods_sold_cost", "Cost of Goods Sold (Costing)", CAT, "Production cost adjusted for finished goods stock.",
  "cogs costing finished goods", [m("production", "Cost of production", "690000"), m("opening", "Opening finished goods", "50000"),
                                  m("closing", "Closing finished goods", "70000")],
  [mo("COGS", "production+opening-closing")], "COGS = Cost of production + Opening stock − Closing stock")
C("total_cost", "Total Cost", CAT, "Cost of goods sold plus selling and distribution overheads.",
  "total cost costing", [m("cogs", "Cost of goods sold", "670000"), m("selling", "Selling overheads", "60000"),
                         m("distribution", "Distribution overheads", "30000")],
  [mo("Total cost", "cogs+selling+distribution")], "Total cost = COGS + Selling + Distribution overheads")
C("cost_per_unit", "Cost per Unit", CAT, "Total cost divided by number of units.", "cost per unit",
  [m("total", "Total cost", "760000"), n("units", "Number of units", "10000")],
  [mo("Cost per unit", "total/units")], "Cost per unit = Total cost ÷ Units")
C("contribution", "Contribution", CAT, "Sales less variable cost.", "contribution marginal costing",
  [m("sales", "Sales", "1000000"), m("variable", "Variable cost", "600000")],
  [mo("Contribution", "sales-variable"), pc("Contribution %", "(sales-variable)/sales*100")],
  "Contribution = Sales − Variable cost")
C("pv_ratio", "P/V Ratio", CAT, "Contribution as a percentage of sales.", "pv ratio profit volume",
  [m("sales", "Sales", "1000000"), m("variable", "Variable cost", "600000")],
  [pc("P/V ratio", "(sales-variable)/sales*100")], "P/V ratio = Contribution ÷ Sales × 100")
C("bep_units", "Break-Even Point (Units)", CAT, "Units required to cover fixed costs.",
  "bep break even point units", [m("fixed", "Fixed cost", "300000"), m("price", "Selling price per unit", "100"),
                                 m("variable", "Variable cost per unit", "60")],
  [nu("BEP (units)", "fixed/(price-variable)"), mo("BEP sales", "fixed/(price-variable)*price")],
  "BEP units = Fixed cost ÷ (Price − Variable cost per unit)", home=True)
C("bep_sales", "Break-Even Sales", CAT, "Sales value needed to break even.", "break even sales",
  [m("fixed", "Fixed cost", "300000"), p("pv", "P/V ratio %", "40")],
  [mo("Break-even sales", "fixed/(pv/100)")], "BEP sales = Fixed cost ÷ P/V ratio")
C("margin_of_safety", "Margin of Safety", CAT, "Sales above break-even and resulting profit.",
  "mos margin safety", [m("sales", "Actual sales", "1200000"), m("be_sales", "Break-even sales", "750000"),
                        p("pv", "P/V ratio %", "40")],
  [mo("Margin of safety", "sales-be_sales"), pc("MOS %", "(sales-be_sales)/sales*100"),
   mo("Profit from MOS", "(sales-be_sales)*pv/100")], "MOS = Actual sales − Break-even sales")
C("target_profit", "Target Profit Calculator", CAT, "Sales or units needed for a desired profit.",
  "target profit sales units", [m("fixed", "Fixed cost", "300000"), m("target", "Desired profit", "200000"),
                                p("pv", "P/V ratio %", "40")],
  [mo("Required sales", "(fixed+target)/(pv/100)")], "Required sales = (Fixed cost + Target profit) ÷ P/V ratio")
C("required_sales_units", "Required Sales (Units)", CAT, "Units needed for a target profit.",
  "required units target profit", [m("fixed", "Fixed cost", "300000"), m("target", "Target profit", "200000"),
                                   m("price", "Selling price per unit", "100"), m("variable", "Variable cost per unit", "60")],
  [nu("Required units", "(fixed+target)/(price-variable)")], "Units = (Fixed cost + Target profit) ÷ Contribution per unit")
C("profit_volume_analysis", "Profit Volume Analysis", CAT, "Profit at different sales levels.",
  "pv analysis profit", [m("sales", "Sales", "1000000"), p("pv", "P/V ratio %", "40"), m("fixed", "Fixed cost", "300000")],
  [mo("Contribution", "sales*pv/100"), mo("Profit", "sales*pv/100-fixed"), mo("BEP sales", "fixed/(pv/100)")],
  "Profit = Sales × P/V ratio − Fixed cost")
C("variable_cost_ratio", "Variable Cost Ratio", CAT, "Variable cost as a percentage of sales.",
  "variable cost ratio", [m("sales", "Sales", "1000000"), m("variable", "Variable cost", "600000")],
  [pc("Variable cost ratio", "variable/sales*100")], "Variable cost ratio = Variable cost ÷ Sales × 100")
C("eoq", "Economic Order Quantity", CAT, "Optimal order size balancing ordering and holding costs.",
  "eoq economic order quantity inventory", [n("demand", "Annual demand (units)", "12000"), m("ordering", "Ordering cost per order", "500"),
                                           m("holding", "Holding cost per unit p.a.", "10")],
  [nu("EOQ (units)", "sqrt(2*demand*ordering/holding)"),
   mo("Ordering cost at EOQ", "demand/sqrt(2*demand*ordering/holding)*ordering"),
   mo("Holding cost at EOQ", "sqrt(2*demand*ordering/holding)/2*holding")],
  "EOQ = √(2 × Annual demand × Ordering cost ÷ Holding cost)",
  note="The third line shows average holding cost; total relevant cost is shown as ordering cost at EOQ.")
C("reorder_level", "Reorder Level", CAT, "Stock level at which a new order is placed.",
  "reorder level inventory", [n("max_use", "Maximum daily usage", "100"), n("max_lead", "Maximum lead time (days)", "20")],
  [nu("Reorder level", "max_use*max_lead")], "Reorder level = Maximum usage × Maximum lead time")
C("minimum_stock_level", "Minimum Stock Level", CAT, "Safety stock level.",
  "minimum stock level", [n("reorder", "Reorder level", "2000"), n("avg_use", "Average daily usage", "80"),
                          n("avg_lead", "Average lead time (days)", "15")],
  [nu("Minimum stock level", "reorder-avg_use*avg_lead")], "Minimum level = Reorder level − (Average usage × Average lead time)")
C("maximum_stock_level", "Maximum Stock Level", CAT, "Highest desirable stock level.",
  "maximum stock level", [n("reorder", "Reorder level", "2000"), n("reorder_qty", "Reorder quantity", "1500"),
                          n("min_use", "Minimum daily usage", "60"), n("max_lead", "Maximum lead time", "20")],
  [nu("Maximum stock level", "reorder+reorder_qty-min_use*max_lead")],
  "Maximum = Reorder level + Reorder quantity − (Minimum usage × Maximum lead time)")
C("average_stock_level", "Average Stock Level", CAT, "Mean inventory level.", "average stock level",
  [n("min", "Minimum level", "800"), n("max", "Maximum level", "2900")],
  [nu("Average stock level", "(min+max)/2")], "Average = (Minimum + Maximum) ÷ 2")
C("inventory_holding_cost", "Inventory Holding Cost", CAT, "Annual cost of holding stock.",
  "holding cost carrying cost", [m("avg_stock", "Average stock value", "500000"), p("rate", "Holding cost % p.a.", "20")],
  [mo("Annual holding cost", "partpct(avg_stock,rate)")], "Holding cost = Average stock × Rate ÷ 100")
C("ordering_cost", "Ordering Cost", CAT, "Total annual ordering cost.", "ordering cost",
  [n("orders", "Number of orders", "12"), m("cost", "Cost per order", "500")],
  [mo("Total ordering cost", "orders*cost")], "Total = Number of orders × Cost per order")
C("fifo", "FIFO Inventory Valuation", CAT, "Value of issues and closing stock under FIFO.",
  "fifo first in first out inventory", [n("qty1", "First batch quantity", "100"), m("rate1", "First batch rate", "10"),
                                       n("qty2", "Second batch quantity", "100"), m("rate2", "Second batch rate", "12"),
                                       n("issued", "Units issued", "150")],
  [mo("Value of issue", "min(issued,qty1)*rate1+max(0,issued-qty1)*rate2"),
   mo("Closing stock value", "qty1*rate1+qty2*rate2-(min(issued,qty1)*rate1+max(0,issued-qty1)*rate2)")],
  "FIFO issues the oldest batch first")
C("lifo", "LIFO Inventory Valuation", CAT, "Value of issues and closing stock under LIFO.",
  "lifo last in first out inventory", [n("qty1", "First batch quantity", "100"), m("rate1", "First batch rate", "10"),
                                       n("qty2", "Second batch quantity", "100"), m("rate2", "Second batch rate", "12"),
                                       n("issued", "Units issued", "150")],
  [mo("Value of issue", "min(issued,qty2)*rate2+max(0,issued-qty2)*rate1"),
   mo("Closing stock value", "qty1*rate1+qty2*rate2-(min(issued,qty2)*rate2+max(0,issued-qty2)*rate1)")],
  "LIFO issues the newest batch first")
C("weighted_average_cost", "Weighted Average Cost", CAT, "Weighted average rate and issue value.",
  "weighted average inventory", [n("qty1", "Batch 1 quantity", "100"), m("rate1", "Batch 1 rate", "10"),
                                 n("qty2", "Batch 2 quantity", "100"), m("rate2", "Batch 2 rate", "12"),
                                 n("issued", "Units issued", "150")],
  [mo("Weighted average rate", "(qty1*rate1+qty2*rate2)/(qty1+qty2)"),
   mo("Value of issue", "issued*(qty1*rate1+qty2*rate2)/(qty1+qty2)")],
  "Average rate = Total value ÷ Total quantity")
C("labour_cost", "Labour Cost", CAT, "Total labour cost including employer contributions.",
  "labour cost", [m("wages", "Wages", "300000"), m("pf", "Provident fund", "30000"), m("other", "Other labour cost", "20000")],
  [mo("Total labour cost", "sum(wages,pf,other)")], "Total = Wages + Contributions + Other costs")
C("time_rate", "Time Rate System", CAT, "Wages under the time-rate system.",
  "time rate wages", [n("hours", "Hours worked", "160"), m("rate", "Rate per hour", "100"),
                      n("ot_hours", "Overtime hours", "10"), m("ot_rate", "Overtime rate per hour", "150")],
  [mo("Total wages", "hours*rate+ot_hours*ot_rate")], "Wages = Hours × Rate + Overtime hours × Overtime rate")
C("piece_rate", "Piece Rate System", CAT, "Wages under the piece-rate system.",
  "piece rate wages", [n("units", "Units produced", "5000"), m("rate", "Rate per unit", "20")],
  [mo("Total wages", "units*rate")], "Wages = Units × Rate per unit")
C("overtime", "Overtime Premium", CAT, "Overtime wages and premium.",
  "overtime premium wages", [n("hours", "Normal hours", "160"), m("rate", "Normal rate per hour", "100"),
                             n("ot_hours", "Overtime hours", "20"), m("ot_multiplier", "Overtime multiplier", "2")],
  [mo("Normal wages", "hours*rate"), mo("Overtime wages", "ot_hours*rate*ot_multiplier"),
   mo("Overtime premium", "ot_hours*rate*(ot_multiplier-1)")],
  "Premium = Overtime hours × Normal rate × (Multiplier − 1)")
C("labour_turnover", "Labour Turnover", CAT, "Employee turnover percentage.",
  "labour turnover attrition", [n("separations", "Separations", "20"), n("opening", "Opening workers", "200"),
                                n("closing", "Closing workers", "220")],
  [pc("Labour turnover", "separations/((opening+closing)/2)*100")], "Turnover = Separations ÷ Average workers × 100")
C("idle_time", "Idle Time Cost", CAT, "Cost of idle labour time.", "idle time cost",
  [n("hours", "Idle hours", "40"), m("rate", "Labour rate per hour", "100")],
  [mo("Idle time cost", "hours*rate")], "Cost = Idle hours × Rate per hour")
C("labour_efficiency", "Labour Efficiency Ratio", CAT, "Standard hours versus actual hours.",
  "labour efficiency", [n("standard", "Standard hours", "160"), n("actual", "Actual hours", "180")],
  [pc("Efficiency ratio", "standard/actual*100")], "Efficiency = Standard hours ÷ Actual hours × 100")
C("overhead_absorption_rate", "Overhead Absorption Rate", CAT, "Overhead rate per labour hour.",
  "overhead absorption rate", [m("overheads", "Production overheads", "500000"), n("hours", "Labour hours", "25000")],
  [mo("Rate per labour hour", "overheads/hours")], "OAR = Overheads ÷ Labour hours")
C("machine_hour_rate", "Machine Hour Rate", CAT, "Cost per machine hour.",
  "machine hour rate overhead", [m("overheads", "Machine overheads", "300000"), n("hours", "Machine hours", "10000"),
                                 m("setup", "Setup cost per job", "1000"), n("jobs", "Number of jobs", "50")],
  [mo("Machine hour rate", "(overheads+setup*jobs)/hours")], "Rate = (Machine overheads + Setup costs) ÷ Machine hours")
C("labour_hour_rate", "Labour Hour Rate", CAT, "Overhead cost per direct labour hour.",
  "labour hour rate", [m("overheads", "Overheads", "400000"), n("hours", "Direct labour hours", "20000")],
  [mo("Labour hour rate", "overheads/hours")], "Rate = Overheads ÷ Direct labour hours")
C("departmental_overhead", "Departmental Overhead Distribution", CAT, "Allocate overheads using a base percentage.",
  "departmental overhead distribution", [m("total", "Total overheads", "300000"), p("a", "Department A share %", "60")],
  [mo("Department A", "partpct(total,a)"), mo("Department B", "total-partpct(total,a)")],
  "Allocation = Total overheads × Department share %")

# ---------------- M. Management Accounting ----------------
CAT = "Management Accounting"
C("budget_variance", "Budget Variance", CAT, "Difference between budgeted and actual figures.",
  "budget variance favourable adverse", [m("budget", "Budgeted amount", "500000"), m("actual", "Actual amount", "550000"),
                                         s("type", "Variance of", ["Cost / expense|1", "Revenue|2"])],
  [mo("Variance", "actual-budget"), mo("Favourable", "if(type==1,max(0,budget-actual),max(0,actual-budget))"),
   mo("Adverse", "if(type==1,max(0,actual-budget),max(0,budget-actual))")],
  "Variance = Actual − Budget · A lower cost or higher revenue is favourable")
C("material_cost_variance", "Material Cost Variance", CAT, "Standard versus actual material cost.",
  "material cost variance", [m("std_qty", "Standard quantity", "1000"), m("std_price", "Standard price", "50"),
                             m("actual_qty", "Actual quantity", "1100"), m("actual_price", "Actual price", "52")],
  [mo("Standard cost", "std_qty*std_price"), mo("Actual cost", "actual_qty*actual_price"),
   mo("Variance (adverse if positive)", "actual_qty*actual_price-std_qty*std_price")],
  "MCV = (Actual qty × Actual price) − (Standard qty × Standard price)")
C("material_price_variance", "Material Price Variance", CAT, "Price variance on actual quantity.",
  "material price variance", [m("std_price", "Standard price", "50"), m("actual_price", "Actual price", "52"),
                              m("actual_qty", "Actual quantity", "1100")],
  [mo("Price variance (adverse if positive)", "(actual_price-std_price)*actual_qty")],
  "MPV = (Actual price − Standard price) × Actual quantity")
C("material_usage_variance", "Material Usage Variance", CAT, "Usage variance at standard price.",
  "material usage variance", [m("std_qty", "Standard quantity", "1000"), m("actual_qty", "Actual quantity", "1100"),
                              m("std_price", "Standard price", "50")],
  [mo("Usage variance (adverse if positive)", "(actual_qty-std_qty)*std_price")],
  "MUV = (Actual quantity − Standard quantity) × Standard price")
C("labour_cost_variance", "Labour Cost Variance", CAT, "Standard versus actual labour cost.",
  "labour cost variance", [n("std_hours", "Standard hours", "1000"), m("std_rate", "Standard rate", "100"),
                           n("actual_hours", "Actual hours", "1100"), m("actual_rate", "Actual rate", "105")],
  [mo("Variance (adverse if positive)", "actual_hours*actual_rate-std_hours*std_rate")],
  "LCV = (Actual hours × Actual rate) − (Standard hours × Standard rate)")
C("labour_rate_variance", "Labour Rate Variance", CAT, "Rate variance on actual hours.",
  "labour rate variance", [m("std_rate", "Standard rate", "100"), m("actual_rate", "Actual rate", "105"),
                           n("actual_hours", "Actual hours", "1100")],
  [mo("Rate variance (adverse if positive)", "(actual_rate-std_rate)*actual_hours")],
  "LRV = (Actual rate − Standard rate) × Actual hours")
C("labour_efficiency_variance", "Labour Efficiency Variance", CAT, "Efficiency variance at standard rate.",
  "labour efficiency variance", [n("std_hours", "Standard hours", "1000"), n("actual_hours", "Actual hours", "1100"),
                                 m("std_rate", "Standard rate", "100")],
  [mo("Efficiency variance (adverse if positive)", "(actual_hours-std_hours)*std_rate")],
  "LEV = (Actual hours − Standard hours) × Standard rate")
C("sales_variance", "Sales Variance", CAT, "Sales value variance and price variance.",
  "sales variance", [m("std_price", "Budgeted price", "100"), m("actual_price", "Actual price", "95"),
                     n("std_qty", "Budgeted quantity", "10000"), n("actual_qty", "Actual quantity", "12000")],
  [mo("Sales value variance", "actual_price*actual_qty-std_price*std_qty"),
   mo("Price variance (adverse if negative)", "(actual_price-std_price)*actual_qty"),
   mo("Volume variance (favourable if positive)", "(actual_qty-std_qty)*std_price")],
  "Value variance = Actual sales − Budgeted sales")
C("fixed_overhead_variance", "Fixed Overhead Variance", CAT, "Fixed overhead expenditure variance.",
  "fixed overhead variance", [m("budgeted", "Budgeted fixed overhead", "300000"), m("actual", "Actual fixed overhead", "320000")],
  [mo("Expenditure variance (adverse if positive)", "actual-budgeted")], "Variance = Actual − Budgeted")
C("variable_overhead_variance", "Variable Overhead Variance", CAT, "Variable overhead expenditure variance.",
  "variable overhead variance", [m("std_rate", "Standard variable overhead rate per hour", "20"),
                                 n("actual_hours", "Actual hours", "10000"), m("actual", "Actual variable overhead", "210000")],
  [mo("Expenditure variance (adverse if positive)", "actual-std_rate*actual_hours")],
  "Variance = Actual overhead − (Standard rate × Actual hours)")
C("flexible_budget", "Flexible Budget", CAT, "Budget at a different activity level.",
  "flexible budget", [n("budget_units", "Budgeted units", "10000"), n("actual_units", "Actual units", "12000"),
                      m("fixed", "Fixed cost", "200000"), m("variable", "Variable cost per unit", "50")],
  [mo("Flexible budget cost", "fixed+variable*actual_units"), mo("Budget cost at original level", "fixed+variable*budget_units"),
   mo("Increase due to activity", "variable*(actual_units-budget_units)")],
  "Flexible budget = Fixed cost + (Variable rate × Actual units)")
C("cash_budget", "Cash Budget", CAT, "Closing cash after receipts and payments.",
  "cash budget", [m("opening", "Opening cash", "100000"), m("receipts", "Cash receipts", "800000"),
                  m("payments", "Cash payments", "700000")],
  [mo("Closing cash", "opening+receipts-payments"), mo("Net cash flow", "receipts-payments")],
  "Closing cash = Opening cash + Receipts − Payments")
C("production_budget", "Production Budget", CAT, "Units to produce from sales and stock plans.",
  "production budget", [n("sales", "Budgeted sales units", "10000"), n("closing", "Desired closing stock", "2000"),
                        n("opening", "Opening stock", "1500")],
  [nu("Units to produce", "sales+closing-opening")], "Production = Sales + Closing stock − Opening stock")
C("material_purchase_budget", "Material Purchase Budget", CAT, "Materials to purchase for the production plan.",
  "material purchase budget", [n("production", "Production units", "10500"), n("material_per_unit", "Material per unit (kg)", "2"),
                               n("closing", "Desired closing material", "3000"), n("opening", "Opening material", "2000")],
  [nu("Material to purchase (kg)", "production*material_per_unit+closing-opening")],
  "Purchases = Production requirement + Closing stock − Opening stock")
C("sales_budget", "Sales Budget", CAT, "Budgeted sales revenue from units and price.",
  "sales budget", [n("units", "Budgeted units", "12000"), m("price", "Selling price per unit", "100")],
  [mo("Budgeted sales", "units*price")], "Sales budget = Units × Price")
C("fund_flow", "Fund Flow Statement", CAT, "Working capital change from current assets and liabilities.",
  "fund flow statement working capital", [m("ca", "Current assets closing", "500000"), m("cl", "Current liabilities closing", "300000"),
                                          m("oca", "Current assets opening", "400000"), m("ocl", "Current liabilities opening", "250000")],
  [mo("Closing working capital", "ca-cl"), mo("Opening working capital", "oca-ocl"),
   mo("Change in working capital", "(ca-cl)-(oca-ocl)")], "Change = Closing WC − Opening WC")
C("payback_period", "Payback Period", CAT, "Years to recover an initial investment.",
  "payback period capital budgeting", [m("investment", "Initial investment", "500000"), m("annual", "Annual cash inflow", "125000")],
  [nu("Payback period (years)", "investment/annual")], "Payback = Initial investment ÷ Annual cash inflow")

# ---------------- N. Advanced Financial Analysis ----------------
CAT = "Advanced Financial Analysis"
C("npv", "Net Present Value", CAT, "NPV of an initial outlay plus four annual cash flows.",
  "npv net present value", [p("rate", "Discount rate %", "10"), m("initial", "Initial investment (outflow)", "500000"),
                            m("cf1", "Year 1", "150000"), m("cf2", "Year 2", "160000"),
                            m("cf3", "Year 3", "170000"), m("cf4", "Year 4", "180000")],
  [mo("NPV", "npv(rate,-initial,cf1,cf2,cf3,cf4)"), mo("Total undiscounted cash inflow", "sum(cf1,cf2,cf3,cf4)")],
  "NPV = Σ CFₜ ÷ (1 + r)^t − Initial investment", home=True,
  steps=["Discount rate = {{r:rate}}%",
         "Cash flows: −{{m:initial}}, {{m:cf1}}, {{m:cf2}}, {{m:cf3}}, {{m:cf4}}",
         "NPV = {{m:npv(rate,-initial,cf1,cf2,cf3,cf4)}}"])
C("irr", "Internal Rate of Return", CAT, "IRR from an initial outflow and four inflows.",
  "irr internal rate return", [m("initial", "Initial investment", "500000"), m("cf1", "Year 1", "150000"),
                               m("cf2", "Year 2", "160000"), m("cf3", "Year 3", "170000"), m("cf4", "Year 4", "180000")],
  [pc("IRR", "irr(-initial,cf1,cf2,cf3,cf4)")], "IRR is the rate at which NPV equals zero",
  note="Solved by iteration; assumes a conventional cash-flow series with one sign change.")
C("mirr", "Modified IRR", CAT, "MIRR with explicit finance and reinvestment rates.",
  "mirr modified irr", [m("initial", "Initial outflow", "500000"), m("cf1", "Year 1", "150000"),
                        m("cf2", "Year 2", "160000"), m("cf3", "Year 3", "170000"),
                        p("reinvest", "Reinvestment rate %", "8"), p("finance", "Finance rate %", "10"), n("years", "Years", "3")],
  [mo("Terminal value of inflows", "cf1*(1+reinvest/100)^2+cf2*(1+reinvest/100)+cf3"),
   pc("MIRR", "(pow((cf1*(1+reinvest/100)^2+cf2*(1+reinvest/100)+cf3)/initial,1/years)-1)*100")],
  "MIRR = (Terminal value of inflows ÷ Initial outflow)^(1 ÷ n) − 1")
C("discounted_payback", "Discounted Payback Period", CAT, "Years to recover investment in present-value terms.",
  "discounted payback", [p("rate", "Discount rate %", "10"), m("initial", "Initial investment", "500000"),
                         m("annual", "Equal annual cash inflow", "150000"), n("years", "Project life", "6")],
  [mo("PV of each inflow", "annual/(1+rate/100)"),
   nu("Discounted payback (years)", "initial/(annual/(1+rate/100))"),
   mo("PV of all inflows", "annual*((1-(1+rate/100)^(-years))/(rate/100))")],
  "Discounted payback = Initial investment ÷ Discounted annual inflow")
C("arr", "Accounting Rate of Return", CAT, "ARR based on average annual profit.",
  "arr accounting rate return", [m("profit", "Total accounting profit", "300000"), n("years", "Years", "5"),
                                 m("investment", "Initial investment", "1000000"), m("scrap", "Scrap value", "100000")],
  [pc("ARR", "(profit/years)/((investment+scrap)/2)*100")], "ARR = Average annual profit ÷ Average investment × 100")
C("cagr", "CAGR Calculator", CAT, "Compound annual growth rate.",
  "cagr growth rate", [m("begin", "Beginning value", "100000"), m("end", "Ending value", "180000"), n("years", "Years", "5")],
  [pc("CAGR", "cagr(begin,end,years)")], "CAGR = (Ending ÷ Beginning)^(1 ÷ Years) − 1", home=True)
C("roe_advanced", "Return on Equity (Advanced)", CAT, "ROE with average equity and leverage effect.",
  "roe equity", [m("np", "Net profit", "200000"), m("equity_open", "Opening equity", "900000"),
                 m("equity_close", "Closing equity", "1100000")],
  [pc("ROE", "np/((equity_open+equity_close)/2)*100")], "ROE = Net profit ÷ Average equity × 100")
C("roa", "Return on Assets", CAT, "Net profit as a percentage of average total assets.",
  "roa return assets", [m("np", "Net profit", "200000"), m("assets_open", "Opening assets", "1500000"),
                        m("assets_close", "Closing assets", "1700000")],
  [pc("ROA", "np/((assets_open+assets_close)/2)*100")], "ROA = Net profit ÷ Average total assets × 100")
C("roce_advanced", "ROCE (Advanced)", CAT, "Return on average capital employed.",
  "roce capital employed", [m("ebit", "EBIT", "300000"), m("capital_open", "Opening capital employed", "1200000"),
                            m("capital_close", "Closing capital employed", "1500000")],
  [pc("ROCE", "ebit/((capital_open+capital_close)/2)*100")], "ROCE = EBIT ÷ Average capital employed × 100")
C("ebitda", "EBITDA", CAT, "Earnings before interest, tax, depreciation and amortisation.",
  "ebitda", [m("op", "Operating profit", "400000"), m("depreciation", "Depreciation", "80000"),
             m("amortisation", "Amortisation", "20000")],
  [mo("EBITDA", "op+depreciation+amortisation")], "EBITDA = Operating profit + Depreciation + Amortisation")
C("ebit_advanced", "EBIT (Advanced)", CAT, "Earnings before interest and tax from operating profit.",
  "ebit", [m("ebitda", "EBITDA", "500000"), m("depreciation", "Depreciation", "60000"),
           m("amortisation", "Amortisation", "10000")],
  [mo("EBIT", "ebitda-depreciation-amortisation")], "EBIT = EBITDA − Depreciation − Amortisation")
C("enterprise_value", "Enterprise Value", CAT, "Market capitalisation plus debt, minus cash.",
  "ev enterprise value valuation", [m("market_cap", "Market capitalisation", "5000000"), m("debt", "Total debt", "1000000"),
                                    m("cash", "Cash & equivalents", "500000"), m("minority", "Minority interest", "100000")],
  [mo("Enterprise value", "market_cap+debt+minority-cash")], "EV = Market cap + Debt + Minority interest − Cash")
C("dscr", "Debt Service Coverage Ratio", CAT, "Operating income available for debt service.",
  "dscr debt service coverage", [m("ebitda", "EBITDA", "500000"), m("interest", "Interest", "100000"),
                                 m("principal", "Principal repayment", "200000"), m("tax", "Tax paid", "50000")],
  [ra("DSCR", "(ebitda-tax)/(interest+principal)")], "DSCR = (EBITDA − Tax) ÷ (Interest + Principal repayment)")
C("dividend_yield", "Dividend Yield", CAT, "Dividend per share as a percentage of market price.",
  "dividend yield shares", [m("dividend", "Dividend per share", "10"), m("price", "Market price per share", "200")],
  [pc("Dividend yield", "dividend/price*100")], "Yield = Dividend per share ÷ Market price × 100")
C("eps_advanced", "Earnings Per Share (Advanced)", CAT, "EPS using weighted average shares.",
  "eps", [m("profit", "Profit attributable to equity holders", "600000"), n("shares", "Weighted average shares", "200000")],
  [mo("EPS", "profit/shares")], "EPS = Profit attributable ÷ Weighted average shares")
C("pe_ratio", "Price-to-Earnings Ratio", CAT, "Market price divided by earnings per share.",
  "pe ratio valuation", [m("price", "Market price per share", "250"), m("eps", "Earnings per share", "25")],
  [ra("P/E ratio", "price/eps")], "P/E = Market price per share ÷ EPS")
C("book_value_per_share", "Book Value Per Share", CAT, "Net asset value per equity share.",
  "book value per share", [m("equity", "Shareholders' funds", "2000000"), m("pref", "Preference share capital", "200000"),
                           n("shares", "Equity shares", "100000")],
  [mo("Book value per share", "(equity-pref)/shares")], "BVPS = (Equity funds − Preference capital) ÷ Equity shares")
C("free_cash_flow", "Free Cash Flow", CAT, "Operating cash flow less capital expenditure.",
  "fcf free cash flow", [m("operating", "Operating cash flow", "500000"), m("capex", "Capital expenditure", "200000")],
  [mo("Free cash flow", "operating-capex")], "FCF = Operating cash flow − Capital expenditure")
C("working_capital_analysis", "Working Capital Analysis", CAT, "Working capital and its share of current assets.",
  "working capital analysis", [m("ca", "Current assets", "600000"), m("cl", "Current liabilities", "350000")],
  [mo("Working capital", "ca-cl"), pc("WC as % of current assets", "(ca-cl)/ca*100"), ra("Current ratio", "ca/cl")],
  "WC = Current assets − Current liabilities")
C("financial_leverage", "Financial Leverage", CAT, "Assets divided by equity.",
  "financial leverage ratio", [m("assets", "Total assets", "2000000"), m("equity", "Shareholders' funds", "800000")],
  [ra("Financial leverage", "assets/equity")], "Leverage = Total assets ÷ Shareholders' funds")

# ---------------- O. Professional Accounting Utilities ----------------
CAT = "Professional Accounting Utilities"
C("debit_credit_balancing", "Debit/Credit Balancing", CAT, "Check whether debits equal credits.",
  "debit credit balance trial", [m("debit", "Total debits", "500000"), m("credit", "Total credits", "500000")],
  [mo("Difference", "debit-credit"), nu("Balanced?", "if(abs(debit-credit)<0.01,1,0)")], "Difference = Debits − Credits")
C("trial_balance", "Trial Balance Verification", CAT, "Verify total debits and credits by account list.",
  "trial balance verify", [m("d1", "Debit account 1", "300000"), m("d2", "Debit account 2", "200000"),
                           m("c1", "Credit account 1", "400000"), m("c2", "Credit account 2", "100000")],
  [mo("Total debits", "d1+d2"), mo("Total credits", "c1+c2"), mo("Difference", "d1+d2-c1-c2")],
  "Total debits must equal total credits")
C("journal_entry", "Journal Entry Calculator", CAT, "Balance a journal entry with a balancing figure.",
  "journal entry debit credit", [m("debit", "Debit amount", "100000"), m("credit1", "First credit", "60000")],
  [mo("Balancing credit", "debit-credit1"), mo("Total credits", "debit")], "Balancing figure = Debit − Other credits")
C("ledger_balance", "Ledger Balance", CAT, "Closing ledger balance after debits and credits.",
  "ledger balance", [m("opening", "Opening balance (Dr + / Cr −)", "50000"), m("debits", "Total debits", "200000"),
                     m("credits", "Total credits", "180000")],
  [mo("Closing balance", "opening+debits-credits"),
   nu("Side", "if(opening+debits-credits>=0,1,2)")],
  "Closing = Opening + Debits − Credits", note="A positive result is a debit balance; negative is a credit balance.")
C("bank_reconciliation", "Bank Reconciliation", CAT, "Adjusted bank balance from the bank statement.",
  "bank reconciliation brs", [m("statement", "Bank statement balance", "500000"), m("deposits", "Deposits not credited", "50000"),
                              m("cheques", "Cheques not presented", "80000"), m("errors", "Bank errors (add if favourable)", "5000")],
  [mo("Adjusted bank balance", "statement+deposits-cheques+errors")],
  "Adjusted balance = Statement + Deposits in transit − Unpresented cheques ± Errors")
C("cash_book_reconciliation", "Cash Book Reconciliation", CAT, "Adjusted cash book balance.",
  "cash book reconciliation", [m("cashbook", "Cash book balance", "480000"), m("direct", "Direct deposits", "30000"),
                               m("charges", "Bank charges", "2000"), m("errors", "Errors (add if favourable)", "1000")],
  [mo("Adjusted cash book balance", "cashbook+direct-charges+errors")],
  "Adjusted = Cash book + Direct deposits − Bank charges ± Errors")
C("depreciation_schedule_generator", "Depreciation Schedule Generator", CAT, "SLM schedule with opening and closing values.",
  "depreciation schedule generator", [m("cost", "Asset cost", "500000"), m("residual", "Residual value", "50000"),
                                      n("life", "Useful life", "5"), n("year", "Schedule year", "3")],
  [mo("Annual depreciation", "(cost-residual)/life"),
   mo("Opening WDV this year", "cost-(cost-residual)/life*(year-1)"),
   mo("Depreciation this year", "if(year<=life,(cost-residual)/life,0)"),
   mo("Closing WDV", "max(residual,cost-(cost-residual)/life*year)")],
  "Opening = Cost − Annual × (Year−1) · Closing = Opening − Annual",
  note="Straight-line method; year must be within the useful life for a full charge.")
C("inventory_valuation", "Inventory Valuation", CAT, "Closing stock at cost or net realisable value, whichever is lower.",
  "inventory valuation nrv cost", [n("qty", "Quantity in stock", "1000"), m("cost", "Cost per unit", "50"), m("nrv", "Net realisable value per unit", "45")],
  [mo("Value at cost", "qty*cost"), mo("Value at NRV", "qty*nrv"), mo("Stock value (lower of cost/NRV)", "qty*min(cost,nrv)"),
   mo("Write-down", "qty*max(0,cost-nrv)")], "Inventory = Quantity × min(Cost, NRV)")
C("invoice_calculator", "Invoice Calculator", CAT, "General invoice with line total, discount and tax.",
  "invoice calculator", [m("base", "Taxable amount", "100000"), p("discount", "Discount %", "5"), p("tax", "Tax %", "18")],
  [mo("Net taxable", "base*(1-discount/100)"), mo("Tax", "base*(1-discount/100)*tax/100"),
   mo("Invoice total", "base*(1-discount/100)*(1+tax/100)")], "Total = Taxable × (1−Discount%) × (1+Tax%)")
C("purchase_invoice", "Purchase Invoice", CAT, "Total purchase invoice including GST and freight.",
  "purchase invoice gst freight", [m("goods", "Value of goods", "100000"), p("gst", "GST %", "18"), m("freight", "Freight", "2000")],
  [mo("GST", "partpct(goods,gst)"), mo("Total invoice", "goods+partpct(goods,gst)+freight")],
  "Total = Goods + GST + Freight")
C("sales_invoice", "Sales Invoice", CAT, "Total sales invoice after discount and GST.",
  "sales invoice gst discount", [m("goods", "Value of goods", "100000"), p("discount", "Discount %", "5"), p("gst", "GST %", "18")],
  [mo("Net value", "goods*(1-discount/100)"), mo("GST", "goods*(1-discount/100)*gst/100"),
   mo("Invoice total", "goods*(1-discount/100)*(1+gst/100)")], "Total = Goods × (1−Discount%) × (1+GST%)")
C("payment_allocation", "Payment Allocation", CAT, "Allocate a payment across two outstanding invoices.",
  "payment allocation invoices", [m("payment", "Payment received", "80000"), m("inv1", "Invoice 1 outstanding", "50000"),
                                  m("inv2", "Invoice 2 outstanding", "50000")],
  [mo("Applied to invoice 1", "min(payment,inv1)"), mo("Applied to invoice 2", "max(0,min(inv2,payment-inv1))"),
   mo("Remaining unpaid", "inv1+inv2-payment")], "Payment is applied oldest invoice first")
C("outstanding_balance", "Outstanding Balance", CAT, "Balance after payments and credit notes.",
  "outstanding balance", [m("invoice", "Invoice amount", "100000"), m("paid", "Payments received", "60000"),
                          m("credit", "Credit notes", "10000")],
  [mo("Outstanding", "max(0,invoice-paid-credit)")], "Outstanding = Invoice − Payments − Credit notes")
C("receivable_ageing", "Receivable Ageing", CAT, "Share of receivables in each ageing bucket.",
  "receivable ageing debtors", [m("current", "0–30 days", "200000"), m("d60", "31–60 days", "100000"),
                                m("d90", "61–90 days", "50000"), m("old", "Above 90 days", "20000")],
  [mo("Total receivables", "sum(current,d60,d90,old)"), pc("0–30 days %", "current/(current+d60+d90+old)*100"),
   pc("31–60 days %", "d60/(current+d60+d90+old)*100"), pc("Above 90 days %", "old/(current+d60+d90+old)*100")],
  "Bucket % = Bucket amount ÷ Total receivables × 100")
C("payable_ageing", "Payable Ageing", CAT, "Share of payables in each ageing bucket.",
  "payable ageing creditors", [m("current", "0–30 days", "150000"), m("d60", "31–60 days", "80000"),
                               m("d90", "61–90 days", "30000"), m("old", "Above 90 days", "10000")],
  [mo("Total payables", "sum(current,d60,d90,old)"), pc("0–30 days %", "current/(current+d60+d90+old)*100"),
   pc("Above 90 days %", "old/(current+d60+d90+old)*100")],
  "Bucket % = Bucket amount ÷ Total payables × 100")
C("payroll", "Payroll Calculator", CAT, "Gross salary and net pay after statutory deductions.",
  "payroll salary net pay", [m("basic", "Basic salary", "50000"), m("allowances", "Allowances", "20000"),
                             m("pf", "Provident fund", "6000"), m("tax", "TDS", "5000")],
  [mo("Gross salary", "basic+allowances"), mo("Net pay", "basic+allowances-pf-tax")],
  "Net pay = Gross salary − PF − TDS",
  note="Statutory components and limits depend on jurisdiction — verify the payroll rules used.")
C("salary_breakup", "Salary Breakup", CAT, "Component-wise annual and monthly salary.",
  "salary breakup components", [m("basic", "Basic (monthly)", "30000"), m("hra", "HRA (monthly)", "12000"),
                                m("special", "Special allowance (monthly)", "8000"), m("pf", "PF deduction (monthly)", "4000")],
  [mo("Monthly gross", "basic+hra+special"), mo("Annual gross", "(basic+hra+special)*12"),
   mo("Monthly net", "basic+hra+special-pf"), mo("Annual net", "(basic+hra+special-pf)*12")],
  "Annual = Monthly × 12 · Net = Gross − Deductions")
C("leave_encashment", "Leave Encashment", CAT, "Encashment value of accumulated leave.",
  "leave encashment", [n("days", "Accumulated leave days", "30"), m("daily_wage", "Daily wage", "2000"),
                       p("tax", "Tax rate %", "10")],
  [mo("Encashment amount", "days*daily_wage"), mo("Tax", "days*daily_wage*tax/100"),
   mo("Net encashment", "days*daily_wage*(1-tax/100)")],
  "Encashment = Leave days × Daily wage",
  note="Tax treatment of leave encashment depends on the jurisdiction and service rules.")
C("gratuity", "Gratuity Calculator", CAT, "Gratuity under the 15-days-for-each-year formula.",
  "gratuity 15 days", [m("last_wage", "Last drawn monthly wage", "50000"), n("years", "Completed years of service", "10")],
  [mo("Gratuity", "last_wage/30*15*years"), mo("Maximum (if a cap applies)", "last_wage/30*15*years")],
  "Gratuity = Last wage ÷ 30 × 15 × Years of service",
  note="A statutory ceiling and eligibility rules may apply — verify locally.")
C("bonus", "Bonus Calculator", CAT, "Bonus based on salary and a percentage.",
  "bonus payment", [m("salary", "Eligible salary", "600000"), p("rate", "Bonus %", "8")],
  [mo("Bonus", "partpct(salary,rate)"), mo("Total payout", "salary+partpct(salary,rate)")],
  "Bonus = Eligible salary × Rate ÷ 100")

emit("/data/user/0/ai.antigem/files/home/AndroidProjects/ca-calculator/app/src/main/java/com/antigem/cacalculator/engine/LibraryAdvanced.kt", "advancedCalculators")

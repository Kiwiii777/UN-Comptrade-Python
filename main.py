import comtradeapicall
import tkinter as tk

reporters = comtradeapicall.getReference('reporter')
x = str(input("Enter country: "))

print("YYYY for annual - YYYYMM for monthly")
time = input("Enter time period (Type A for default 202501): ")
if (time == 'A'):
    time = '202501'


search = reporters[reporters['text'].str.contains(x, case=False, na=False)]

# Example: Australia's (36) monthly imports (M) of clocks & watches (HS 91) in May 2022
df = comtradeapicall.previewFinalData(
    typeCode='C',             # 'C' = Commodities (Goods), 'S' = Services
    freqCode='M',             # 'M' = Monthly, 'A' = Annual
    clCode='HS',              # Harmonized System classification
    period=time,          # YYYYMM for monthly, YYYY for annual
    reporterCode=search['id'].iloc[0],        # 36 = Australia (leave None for all)
    cmdCode='91',             # HS code ('TOTAL' for all commodities)
    flowCode='M',             # 'M' = Imports, 'X' = Exports
    partnerCode='0',         # None = all partners, '0' = World
    partner2Code=None,
    customsCode=None,
    motCode=None,
    maxRecords=100,
    format_output='JSON',
    aggregateBy=None,
    breakdownMode='classic',
    countOnly=None,
    includeDesc=True          # Includes human-readable descriptions
)
period = df['period'].iloc[0]
if df.empty:
    print(f"No data available for {x} in period {period}.")
y = df['primaryValue'].iloc[0]
partnerName = search['text'].iloc[0]
reporterCode = df['reporterCode'].iloc[0]
partnerCode = df['partnerCode'].iloc[0]

choice = int(input("Enter your choice:\n1. Reporter Code\n2. Partner Code\n3. Primary Value Flow\n"))

match choice:
    # Value Getters
    case 1:
        print(f"{x} has a reporter code of {reporterCode}")
    case 2:
        print(f"{x} - Current partner code is: {partnerCode}")
    case 3:
        print(f"{x} has a flow of ${y:,.2f}")


# Create the main window
root = tk.Tk()
root.title("My Python Window")
root.geometry("400x300")  # Set width x height in pixels

# Add a simple text label
label = tk.Label(root, text=f"Reporter Name and Code: {search['text'].iloc[0]},{reporterCode}\nPartner Name and Code: {partnerName}, {partnerCode}\nCash Flow: ${y:,.2f}")
label.pack(pady=20)

# Start the event loop to keep the window open
root.mainloop()
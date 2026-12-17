import comtradeapicall

reporters = comtradeapicall.getReference('reporter')
x = str(input("Enter country: "))

search = reporters[reporters['text'].str.contains(x, case=False, na=False)]
print(search[['id', 'text']])

# Example: Australia's (36) monthly imports (M) of clocks & watches (HS 91) in May 2022
df = comtradeapicall.previewFinalData(
    typeCode='C',             # 'C' = Commodities (Goods), 'S' = Services
    freqCode='M',             # 'M' = Monthly, 'A' = Annual
    clCode='HS',              # Harmonized System classification
    period='202501',          # YYYYMM for monthly, YYYY for annual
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

y = df['primaryValue'].iloc[0]

# print(df[['period', 'reporterISO', 'partnerISO', 'flowCode', 'cmdCode', 'primaryValue']].head())
print(f"{x} has a flow of ${y:,.2f}")
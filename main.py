import pandas as pd
print('---PART1 :Pandas Series---')
scores  = [98500, 87200, 76400 ,65100,54800, ]
players = pd.Series(scores,index =['NightWolf', 'StarBlaze','PixelKing','CyperBox','IronStorm'])
print(players)
print()
print('---PART2 :Pandas DataFrame---')
data = {
    'Players': ['NightWolf', 'StarBlaze', 'PixelKing', 'CyperBox', 'IronStorm'],
    'Levels':[42,38,35,30,27],
    'Scores': [98500,87200,76400,65100,54800],
    'Wins':[210,185,162,140,118,]

}
df = pd.DataFrame(data)
print(df)

print()
print('---PART3 : Accessing Rows---')
print('Row 0 (top player):')
print(df.iloc[0])
print()
print('Row 2 and 3:')
print(df.iloc[2:3])

print()
print('---PART4 : Reading a CSV file---')
full_df = pd.read_csv('leaderboard.csv')
print('First 5 rows (head):')
print(full_df.head())
print()
print('Last 5 rows (tail):')    
print(full_df.tail())   
print()
print('Dataset info:')
print(full_df.info())

print()
print('---PART5 : Cleaning Data---')
print('Rows with missing values removed (dropna):')
clean_df = full_df.dropna()
print(clean_df.to_string())
print()
print('Missing values filled with 0 (fillna):')
filled_df = full_df.fillna(0)
print(filled_df.to_string())
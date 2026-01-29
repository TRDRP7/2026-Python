from multiprocessing.reduction import duplicate

from termcolor import colored
from tabulate import tabulate as tab
import pandas as pd

from extraction import filename

filename = 'ncr_ride_bookings.csv'

df = pd.read_csv(filename)

#  --- section 4 :Exact Duplicates

#1. First, let's find out if there are any exact duplicates
duplicate_count = df.duplicated().sum()
print(colored(f'\n Number of exact duplicate row found: {duplicate_count}', 'green'))

#2.Now , we remove them and store them in a new df
#keep='first' means if there are 2 indentical rows , we keep the 1st and delete the 2nd
df_no_duplicates = df.drop_duplicates(keep='first')

print(colored('Logic 5:Removed exact duplicate rows.....', 'red'))
print(colored(f'Total records after removing duplicates :{len(df_no_duplicates)}', 'blue'))
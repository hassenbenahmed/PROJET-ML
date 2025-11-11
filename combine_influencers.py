import pandas as pd
import numpy as np

# Load datasets
top_influencers = pd.read_csv('Top_Influencers.csv')
top_1000 = pd.read_csv('top_1000_instagrammers.csv')

def clean_username(username):
    if pd.isna(username):
        return ''
    return str(username).strip().lower().replace('\n', '').replace(' ', '')

top_influencers['username_clean'] = top_influencers['Channel Info'].apply(clean_username)
top_1000['username_clean'] = top_1000['Name'].apply(clean_username)

existing_usernames = set(top_influencers['username_clean'])
new_influencers = top_1000[~top_1000['username_clean'].isin(existing_usernames)].copy()

print(f"Top_Influencers: {len(top_influencers)} influenceurs")
print(f"Nouveaux à ajouter: {len(new_influencers)} influenceurs")

def convert_followers(val):
    if pd.isna(val):
        return np.nan
    val = str(val).replace('M', '').replace('m', '').strip()
    try:
        return float(val)
    except:
        return np.nan

def convert_engagement(val):
    if pd.isna(val):
        return np.nan
    val_str = str(val)
    is_k = 'K' in val_str or 'k' in val_str
    val_clean = val_str.replace('M', '').replace('m', '').replace('K', '').replace('k', '').strip()
    try:
        num = float(val_clean)
        return num / 1000 if is_k else num
    except:
        return np.nan

new_rows = []
for idx, row in new_influencers.iterrows():
    new_row = {
        'Rank': len(top_influencers) + len(new_rows) + 1,
        'Channel Info': row['Name'],
        'Influence Score': np.nan,
        'Followers': convert_followers(row['Followers']),
        'Avg. Likes': convert_engagement(row['Authentic Engagement']),
        'Posts': np.nan,
        '60-Day Eng Rate': np.nan,
        'New Post Avg. Likes': convert_engagement(row['Engagement Avg.']),
        'Total Likes': np.nan,
        'Country Or Region': row['Audience Country'],
        'Category': row['Category'],
        'Rank_in_1000': row['Rank']
    }
    new_rows.append(new_row)

new_influencers_df = pd.DataFrame(new_rows)

if 'Category' not in top_influencers.columns:
    top_influencers['Category'] = np.nan
if 'Rank_in_1000' not in top_influencers.columns:
    top_influencers['Rank_in_1000'] = np.nan

combined_df = pd.concat([top_influencers, new_influencers_df], ignore_index=True)

if 'username_clean' in combined_df.columns:
    combined_df = combined_df.drop('username_clean', axis=1)

columns_order = [
    'Rank', 'Channel Info', 'Influence Score', 'Followers',
    'Avg. Likes', 'Posts', '60-Day Eng Rate', 'New Post Avg. Likes',
    'Total Likes', 'Country Or Region', 'Category', 'Rank_in_1000'
]
combined_df = combined_df[columns_order]

combined_df.to_csv('Combined_Top_Influencers.csv', index=False)

print(f"\n✅ Dataset combiné créé!")
print(f"Total: {len(combined_df)} influenceurs")
print(f"Avec Influence Score: {combined_df['Influence Score'].notna().sum()}")
print(f"Avec Category: {combined_df['Category'].notna().sum()}")
print(f"Pays: {combined_df['Country Or Region'].nunique()}")
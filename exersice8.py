import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv('finance_liquor_sales.csv')
df['zip_code'] = df['zip_code'].fillna(0).astype(int).astype(str)
zip_product_vol = df.groupby(['zip_code', 'item_description'])['volume_sold_liters'].sum().reset_index()
top_per_zip = zip_product_vol.sort_values(['zip_code', 'volume_sold_liters'], ascending=[True, False])
top_per_zip = top_per_zip.drop_duplicates(subset=['zip_code'])
top_products_count = top_per_zip['item_description'].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_products_count.values, y=top_products_count.index, palette='viridis')
plt.title('Τα 10 Κυρίαρχα Προϊόντα (Σε πόσους Τ.Κ. είναι Νο1)')
plt.xlabel('Αριθμός Ταχυδρομικών Κωδικών')
plt.show()

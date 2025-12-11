import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns   

# 1. Φόρτωση και Προετοιμασία
df = pd.read_csv('finance_liquor_sales.csv')

# Μετατροπή σε αριθμητικό τύπο για ασφάλεια
df['sale_dollars'] = pd.to_numeric(df['sale_dollars'], errors='coerce')

# 2. Υπολογισμοί
# Ομαδοποίηση ανά κατάστημα και άθροιση εσόδων
store_sales = df.groupby('store_name')['sale_dollars'].sum().reset_index()


# Υπολογισμός συνολικών πωλήσεων και ποσοστιαίου μεριδίου
total_sales = store_sales['sale_dollars'].sum()
store_sales['market_share'] = (store_sales['sale_dollars'] / total_sales) * 100
store_sales = store_sales.sort_values('market_share', ascending=False)


#  Οπτικοποιήσεις
# Γράφημα 1: Κυκλικό Διάγραμμα (Pie Chart) 
# Δείχνει το μερίδιο των 10 κορυφαίων καταστημάτων έναντι όλων των υπόλοιπων
top_10 = store_sales.head(10).copy()
others_share = 100 - top_10['market_share'].sum()
others_row = pd.DataFrame([{'store_name': 'Other Stores', 'market_share': others_share}])
plot_data_pie = pd.concat([top_10, others_row], ignore_index=True)


plt.figure(figsize=(10, 8))
plt.pie(plot_data_pie['market_share'], labels=plot_data_pie['store_name'], autopct='%1.1f%%', startangle=140)
plt.title('Μερίδιο Αγοράς: Top 10 Καταστήματα vs Υπόλοιπα')
plt.axis('equal')
plt.show()

# Γράφημα 2: Ραβδόγραμμα (Bar Chart) 
# Τα 20 κορυφαία καταστήματα βάσει τζίρου
top_20 = store_sales.head(20)
plt.figure(figsize=(12, 8))
sns.barplot(data=top_20, y='store_name', x='sale_dollars', palette='viridis')
plt.title('Top 20 Καταστήματα βάσει Συνολικών Εσόδων')
plt.xlabel('Πωλήσεις ($)')
plt.ylabel('Κατάστημα')
plt.show()


#Γράφημα 3: Καμπύλη Συσσώρευσης (Cumulative Distribution) 
# Δείχνει την ανισότητα: Πόσα λίγα καταστήματα ελέγχουν το μεγαλύτερο μέρος της αγοράς
store_sales['cumulative_share'] = store_sales['market_share'].cumsum()
store_sales['percent_of_stores'] = (range(1, len(store_sales) + 1) / len(store_sales)) * 100

plt.figure(figsize=(10, 6))
plt.plot(store_sales['percent_of_stores'], store_sales['cumulative_share'])
plt.plot([0, 100], [0, 100], 'r--', label='Ισοκατανομή') # Γραμμή αναφοράς
plt.title('Συσσωρευτικό Μερίδιο Αγοράς (Καμπύλη Lorenz)')
plt.xlabel('Ποσοστό Καταστημάτων (%)')
plt.ylabel('Ποσοστό Συνολικού Τζίρου (%)')
plt.legend()
plt.grid(True)
plt.show()
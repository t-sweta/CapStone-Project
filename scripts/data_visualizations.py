import matplotlib.pyplot as plt
import seaborn as sns
import os

def perform_eda(df):
    os.makedirs("visualizations", exist_ok=True)

    # Clean the Churn column to ensure no extra categories
    df = df[df['Churn'].isin([0, 1])]
    df['Churn'] = df['Churn'].astype(int)
    df = df.dropna(subset=['Age', 'Tenure', 'Churn'])

    sns.set_style("whitegrid")

    # ========== 1. Age Distribution ==========
    plt.figure(figsize=(10, 6))
    sns.histplot(df['Age'], kde=True, bins=15, color='skyblue')
    plt.title("Age Distribution", fontsize=14)
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig('visualizations/age_distribution.png')
    plt.close()

    # ========== 2. Tenure Distribution ==========
    plt.figure(figsize=(10, 6))
    sns.countplot(data=df, x='Tenure', palette='mako')
    plt.title("Tenure Distribution", fontsize=14)
    plt.xlabel("Tenure (Years)")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig('visualizations/tenure_distribution.png')
    plt.close()

    # ========== 3. Churn Count ==========
    plt.figure(figsize=(7, 5))
    sns.countplot(data=df, x='Churn', palette='Set2')
    plt.title("Churn Count", fontsize=14)
    plt.xlabel("Churn")
    plt.ylabel("Count")
    plt.xticks(ticks=[0, 1], labels=['Not Churned', 'Churned'])
    plt.tight_layout()
    plt.savefig('visualizations/churn_count.png')
    plt.close()

    # ========== 4. Credit Card Ownership vs Churn ==========
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x='HasCrCard', hue='Churn', palette='viridis')
    plt.title("Credit Card Ownership vs Churn", fontsize=14)
    plt.xlabel("Has Credit Card")
    plt.ylabel("Count")
    plt.xticks(ticks=[0, 1], labels=['No Card', 'Has Card'])
    plt.legend(title="Churn", labels=['Not Churned', 'Churned'])
    plt.tight_layout()
    plt.savefig('visualizations/credit_card_vs_churn.png')
    plt.close()

    # ========== 5. Correlation Heatmap ==========
    plt.figure(figsize=(8, 5))
    df_numeric = df.select_dtypes(include=['int64', 'float64'])
    sns.heatmap(df_numeric.corr(), annot=True, cmap='YlGnBu', linewidths=0.5, linecolor='white')
    plt.title("Correlation Matrix", fontsize=14)
    plt.tight_layout()
    plt.savefig('visualizations/correlation_heatmap.png')
    plt.close()

    # ========== 6. Gender Pie Chart ==========
    gender_counts = df['Gender'].value_counts()
    plt.figure(figsize=(6, 6))
    plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', startangle=90, colors=['#66b3ff', '#ff9999'])
    plt.title("Gender Distribution")
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig('visualizations/gender_pie_chart.png')
    plt.close()

    # ========== 7. Churn by Gender Bar Chart ==========
    plt.figure(figsize=(8, 5))
    sns.countplot(data=df, x='Gender', hue='Churn', palette='pastel')
    plt.title("Churn by Gender", fontsize=14)
    plt.xlabel("Gender")
    plt.ylabel("Count")
    plt.legend(title='Churn', labels=['Not Churned', 'Churned'])
    plt.tight_layout()
    plt.savefig('visualizations/churn_by_gender.png')
    plt.close()

    # ========== 8. Boxplot: Balance vs Churn ==========
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x='Churn', y='Balance', palette='Set3')
    plt.title("Customer Balance by Churn", fontsize=14)
    plt.xlabel("Churn")
    plt.ylabel("Balance")
    plt.xticks(ticks=[0, 1], labels=['Not Churned', 'Churned'])
    plt.tight_layout()
    plt.savefig('visualizations/balance_vs_churn_boxplot.png')
    plt.close()

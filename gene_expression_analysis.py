import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the gene expression dataset
data = pd.read_csv("gene_expression.csv")

# Step 2: Calculate average expression
sample_columns = data.columns[1:]
data["Average_Expression"] = data[sample_columns].mean(axis=1)

# Step 3: Sort genes by average expression
sorted_genes = data.sort_values(
    by="Average_Expression",
    ascending=False
)

# Step 4: Select top 10 genes
top_10_genes = sorted_genes.head(10)

# Step 5: Display results
print("\nTop 10 Highly Expressed Genes")
print("--------------------------------")
print(
    top_10_genes[["Gene", "Average_Expression"]]
    .to_string(index=False)
)

# Step 6: Create a bar graph
plt.figure(figsize=(10, 6))

plt.bar(
    top_10_genes["Gene"],
    top_10_genes["Average_Expression"]
)

plt.title("Top 10 Highly Expressed Genes")
plt.xlabel("Gene")
plt.ylabel("Average Expression Level")
plt.xticks(rotation=45)

plt.tight_layout()

# Step 7: Save graph
plt.savefig("top_10_genes.png", dpi=300)

# Step 8: Display graph
plt.show()
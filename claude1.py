import pandas as pd
import matplotlib.pyplot as plt

# == 1. FAYL OXUMAQ ==
df = pd.read_csv("test_data.csv")
print("✅ Fayl oxundu!")

# == 2. TƏMİZLƏMƏK ==
df_temiz = df.dropna()
print(f"✅ Təmizləndi! {df.shape[0] - df_temiz.shape[0]} sətir silindi.")

# == 3. STATİSTİKA ==
print("\n=== SATIŞ HESABATI ===")
print(f"Orta satış:      {df_temiz['Satış'].mean():.0f} AZN")
print(f"Ən yüksək satış: {df_temiz['Satış'].max():.0f} AZN")
print(f"Ən aşağı satış:  {df_temiz['Satış'].min():.0f} AZN")
print(f"Ümumi satış:     {df_temiz['Satış'].sum():.0f} AZN")

print("\n=== AYLARA GÖRƏ SATIŞLAR ===")
print(df_temiz.groupby("Ay")["Satış"].sum())

# == 4. QRAFİK ==
plt.figure(figsize=(8, 5))
plt.bar(df_temiz["Ad"], df_temiz["Satış"], color="steelblue")
plt.title("Satışçılara görə satış")
plt.xlabel("Ad")
plt.ylabel("Satış (AZN)")
plt.tight_layout()
plt.savefig("satis_grafik.png")
plt.show()
print("\n✅ Qrafik saxlandı!")

# == 5. TƏMİZ FAYLIN SAXLANMASI ==
df_temiz.to_csv("hesabat_temiz.csv", index=False)
print("✅ Təmiz fayl saxlandı: hesabat_temiz.csv")

print("\n🎉 Hesabat tamamdır!")
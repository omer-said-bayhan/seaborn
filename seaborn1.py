import pandas as pd
import numpy as np 
import seaborn as sns
import matplotlib.pyplot as plt


np.random.seed(42)# aynı sayıların olmasını sağlıyor
veri_sayisi =100
hesap = np.random.uniform(50,500,veri_sayisi)
bahsis = (hesap*0.12 )+ np.random.normal(0,5,veri_sayisi)# acıkcsı tam anlayamadım


data={
"Toplam_Hesap":hesap,
"Bahsis":bahsis,
"Gun":np.random.choice(["Pazartesi","Salı","Carsamba","Persembe"],veri_sayisi),# veri sayıyından 4 tane seciyor ve  bunlarla da günleri eslestiriyo
"Kisi_sayisi":np.random.randint(1,6,veri_sayisi),
}



df=pd.DataFrame(data)
sns.set_theme(style="darkgrid")
plt.figure(figsize =(10,6))


sns.scatterplot(x="Toplam_Hesap",y="Bahsis",

                hue="Gun", 
                size="Kisi_sayisi", 
                sizes=(20, 200), # Nokta boyutlarının aralığını belirle
                palette="deep", 
                data=df)

plt.title("Restoran Analizi: Hesap ve Bahşiş Uyumu", fontsize=15)
plt.show()
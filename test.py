from oil_formation_volume_factor import Bo
import pandas as pd
import matplotlib.pyplot as plt 

df = pd.read_excel('new pvt_data.xlsx')

#γo = Densithy oil , Ib/f3 / Densithy water(62.4) , Ib/f3
df['γo'] = df['Densithy oil , Ib/f3'] / 62.4
Bo_standing = Bo.Bo_standing(dataframe = df,Temperature_R='reservoir temperature, °R',
                    Gas_Oil_ratio = 'Measured Rs',sp_gr_oil = 'γo',
                    sp_gr_gas = 'γg')

Bo_Glaso = Bo.Bo_Glaso(dataframe = df,Temperature_R='reservoir temperature, °R',
                    Gas_Oil_ratio = 'Measured Rs',sp_gr_oil = 'γo',
                    sp_gr_gas = 'γg')

df_Bo_standing = pd.DataFrame({'pressure psia' : df['pressure, psia'],'Bo Messured':df['oil formation volume factor, bbl/STB'],
                               'Bo standing' : Bo_standing})

df_Bo_Glaso = pd.DataFrame({'pressure psia' : df['pressure, psia'],'Bo Messured':df['oil formation volume factor, bbl/STB'],
                               'Bo Glaso' : Bo_Glaso})

df_Bo_standing.to_excel('compare between messured Vs standing Bo.xlsx',index=False)
df_Bo_Glaso.to_excel('compare between messured Vs Glaso correlation Bo.xlsx',index=False)





plt.plot(df_Bo_standing['pressure psia'],df_Bo_standing['Bo Messured'], label = 'Messured Bo')
plt.plot(df_Bo_standing['pressure psia'],df_Bo_standing['Bo standing'], label = 'Bo standing coreelation')
plt.plot(df_Bo_Glaso['pressure psia'],df_Bo_Glaso['Bo Glaso'], label = 'Bo Glasocoreelation') 

plt.legend()
plt.xlabel('Pressure psia')
plt.ylabel('Oil Formation Volume Factor')
plt.title('compare between messured Vs standing Bo')
plt.savefig('compare between messured Vs standing Bo.png',dpi = 400)
plt.show()


import pandas as pd

# 1. Carga de datos
data = {'inicio_fallo': ['2024-05-01 08:00', '2024-05-05 14:20', '2024-05-12 22:10', '2024-05-20 10:00'],
        'restauracion': ['2024-05-01 08:45', '2024-05-05 14:50', '2024-05-13 01:30', '2024-05-20 10:15']}

df = pd.DataFrame(data)
df['inicio_fallo'] = pd.to_datetime(df['inicio_fallo'])
df['restauracion']  = pd.to_datetime(df['restauracion'])

# 2. Calcular TTR por cada evento
df['TTR_minutos'] = (df['restauracion'] - df['inicio_fallo']).dt.total_seconds() / 60
df['TTR_horas']   = df['TTR_minutos'] / 60

# 3. Métricas Globales
horas_totales          = 720
tiempo_caido_total     = df['TTR_horas'].sum()
tiempo_operativo_total = horas_totales - tiempo_caido_total
num_fallos             = len(df)

mttf           = tiempo_operativo_total / num_fallos
mttr           = df['TTR_horas'].mean()
disponibilidad = (mttf / (mttf + mttr)) * 100

print(f"MTTF (Tiempo medio hasta fallo):   {mttf:.2f} horas")
print(f"MTTR (Tiempo medio de reparación): {mttr:.4f} horas  ({mttr*60:.1f} min)")
print(f"Disponibilidad del Sistema:        {disponibilidad:.4f}%")






import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

suhu = ctrl.Antecedent(np.arange(0, 41, 1), 'suhu')
kelembapan = ctrl.Antecedent(np.arange(0, 101, 1), 'kelembapan')
kipas = ctrl.Consequent(np.arange(0, 101, 1), 'kipas')

suhu['dingin'] = fuzz.trapmf(suhu.universe, [0, 0, 15, 25])
suhu['normal'] = fuzz.trimf(suhu.universe, [15, 25, 35])
suhu['panas'] = fuzz.trapmf(suhu.universe, [25, 35, 40, 40])

kelembapan['kering'] = fuzz.trapmf(kelembapan.universe, [0, 0, 30, 50])
kelembapan['sedang'] = fuzz.trimf(kelembapan.universe, [30, 50, 70])
kelembapan['lembap'] = fuzz.trapmf(kelembapan.universe, [50, 70, 100, 100])

kipas['lambat'] = fuzz.trapmf(kipas.universe, [0, 0, 30, 50])
kipas['sedang'] = fuzz.trimf(kipas.universe, [30, 50, 70])
kipas['cepat'] = fuzz.trapmf(kipas.universe, [50, 70, 100, 100])

aturan1 = ctrl.Rule(suhu['dingin'] | kelembapan['kering'], kipas['lambat'])
aturan2 = ctrl.Rule(suhu['normal'] & kelembapan['sedang'], kipas['sedang'])
aturan3 = ctrl.Rule(suhu['panas'] | kelembapan['lembap'], kipas['cepat'])

engine_kipas = ctrl.ControlSystem([aturan1, aturan2, aturan3])
simulasi_kipas = ctrl.ControlSystemSimulation(engine_kipas)

simulasi_kipas.input['suhu'] = 32         
simulasi_kipas.input['kelembapan'] = 80   

simulasi_kipas.compute()

print(f"Hasil Kecepatan Kipas: {simulasi_kipas.output['kipas']:.2f}%")

kipas.view(sim=simulasi_kipas)
input("Tekan ENTER untuk menutup grafik dan mengakhiri program...")
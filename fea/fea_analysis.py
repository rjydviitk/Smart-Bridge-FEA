import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

length = 100.0  # mm
width = 30.0    # mm
height = 20.0   # mm
load = 500.0    # N

E = 200e3  # MPa
I = (width * height**3) / 12

x = np.linspace(0, length, 100)
y = (load * x**2 * (3*length - 4*x)) / (24 * E * I)

moment = (load * length) / 4
stress = (moment * height/2) / I

df = pd.DataFrame({"Position_mm": x, "Deflection_mm": y})
df.to_csv("results.csv", index=False)

plt.plot(x, y)
plt.title("Deflection of Bridge Under Load")
plt.xlabel("Position along span (mm)")
plt.ylabel("Deflection (mm)")
plt.grid(True)
plt.savefig("plots/deflection.png")
plt.show()

print(f"✅ Max Deflection: {y.max():.4f} mm")
print(f"✅ Max Stress: {stress:.2f} MPa")

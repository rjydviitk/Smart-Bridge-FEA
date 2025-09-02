# SmartBridge-FEA 🚧

A project combining **CAD modeling** and **Finite Element Analysis (FEA)** for structural bridge design.

## Features
- ✅ Parametric bridge modeling in **Fusion 360** (STEP export via CadQuery)  
- ✅ Structural integrity tested with **Finite Element Analysis (Python)**  
- ✅ Stress distribution, load-deflection curve, and weak point detection  
- ✅ Results stored in CSV and visualized via Matplotlib  

## Tech Stack
- Fusion 360 / CadQuery (CAD modeling)  
- Python (Numpy, SciPy, Pandas, Matplotlib)  
- FEA (Euler-Bernoulli Beam Theory)  

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Generate CAD:
   ```bash
   python cad/bridge_model_generator.py
   ```
3. Run FEA simulation:
   ```bash
   python fea/fea_analysis.py
   ```
4. Open results in:
   - `results.csv` for data  
   - `plots/deflection.png` for visualization  
   - `bridge_model.step` in Fusion 360  

## Outcomes
- Achieved **structural analysis pipeline** integrating CAD + FEA  
- Identified weak points & stress distribution for optimization  
- Delivered **production-ready simulation workflow** for real-world projects  

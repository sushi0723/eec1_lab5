import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the data
# skiprows=8 skips the Scopy header lines
# header=0 tells pandas the next line (row 9) contains the column names
filename = 'HPFrequencyResponse.csv'
df = pd.read_csv(filename, skiprows=8)

# 2. Extract columns
# We use .iloc to select by index: [all rows, column index]
# Column 1 is Time(S), Column 2 is CH1(V) (remember Python is 0-indexed)
frequency = df.iloc[:, 1]
magnitude = df.iloc[:, 2]
phase = df.iloc[:, 3]

# 3. Create the magnitude plot
plt.figure(figsize=(10, 6))
plt.semilogx(frequency, magnitude, label='Magnitude Bode Plot', color='blue')
plt.title(f'Magnitude Bode Plot: Faith Zhang')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Magnitude (dB)')
plt.grid(True, which="both")

# 4. Create the phase plot
plt.figure(figsize=(10, 6))
plt.semilogx(frequency, phase, label='Phase Bode Plot', color='blue')
plt.title(f'Phase Bode Plot: Faith Zhang')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Phase (deg)')
plt.grid(True, which="both")

# 5. Show the plot
plt.show()
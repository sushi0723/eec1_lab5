import numpy as np
import pandas as pd

def rc_bode_data(R, C, filter_type, csv_file, meas_freqs, meas_mag_db, meas_phase):
    # Create a dictionary to hold data (similar to MATLAB struct)
    data = {}

    # 1. Theoretical Frequency Range (logspace 10^1 to 10^5, 1000 points)
    data['f_theory'] = np.logspace(1, 5, 1000)
    w = 2 * np.pi * data['f_theory']
    
    # 2. Calculate Theoretical Response (H)
    # Low Pass: H = 1 / (1 + jwRC) | High Pass: H = jwRC / (1 + jwRC)
    if filter_type == 'lp':
        H = 1 / (1 + 1j * w * R * C)
    elif filter_type == 'hp':
        H = (1j * w * R * C) / (1 + 1j * w * R * C)
    else:
        raise ValueError("filter_type must be 'lp' or 'hp'")

    # 3. Magnitude and Phase Theory
    data['mag_theory'] = 20 * np.log10(np.abs(H))
    data['phase_theory'] = np.angle(H, deg=True)

    # 4. Theoretical Cutoff Frequency
    data['fc_theory'] = 1 / (2 * np.pi * R * C)

    # 5. Read CSV Data
    # Using the encoding fix we found earlier
    raw = pd.read_csv(csv_file, skiprows=8, encoding='latin1', header=None).values
    
    data['f_csv'] = raw[:, 1]
    data['mag_csv'] = raw[:, 2]
    data['phase_csv'] = raw[:, 3]

    # 6. Find Experimental Cutoff Frequency (closest to -3dB)
    # We find the index where the absolute difference from -3 is minimized
    idx = np.argmin(np.abs(data['mag_csv'] - (-3)))
    data['fc_csv'] = data['f_csv'][idx]

    # 7. Store additional measurements (converting to column vectors/numpy arrays)
    data['meas_freqs'] = np.array(meas_freqs).flatten()
    data['meas_mag_db'] = np.array(meas_mag_db).flatten()
    data['meas_phase'] = np.array(meas_phase).flatten()

    return data

# Example call
measFreqs = [100, 500, 1000, 2000, 5000, 10000];
measMagdB = [-0.04, -0.87, -3.01, -6.99, -14.14, -20.04];
measPhase = [-5.71, -27.48, -45.00, -63.43, -75.68, -84.29];

my_data = rc_bode_data(1000, 1e-7, 'hp', 'HPFrequencyResponse.csv', measFreqs, measMagdB, measPhase)

print(f"HP Theory Cutoff: {my_data['fc_theory']} Hz")
print(f"HP Measured Cutoff: {my_data['fc_csv']} Hz")

my_data = rc_bode_data(1000, 1e-7, 'lp', 'LPFrequencyResponse.csv', measFreqs, measMagdB, measPhase)

print(f"LP Theory Cutoff: {my_data['fc_theory']} Hz")
print(f"LP Measured Cutoff: {my_data['fc_csv']} Hz")

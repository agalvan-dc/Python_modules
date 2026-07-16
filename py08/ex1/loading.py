#!/usr/bin/env python3

import sys
import importlib
import importlib.metadata


def check_dependencies() -> None:

    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")

    packages = {
        'pandas': 'Data manipulation ready',
        'numpy': 'Numerical computation ready',
        'requests': 'Network access ready',
        'matplotlib': 'Visualization ready'
    }

    missing_packages = []

    for pkg, description in packages.items():
        try:
            importlib.import_module(pkg)
            version = importlib.metadata.version(pkg)
            print(f"[OK] {pkg} ({version}) - {description}")
        except ImportError:
            missing_packages.append(pkg)
            print(f"[FAIL] {pkg} - Not installed")

    if missing_packages:
        print("\nMATRIX ERROR: System failure. "
              "Missing critical neural modules.")
        print("\n--- Pip vs Poetry Instructions ---")
        print("To enter the construct using pip, run:")
        print("  pip install -r requirements.txt")
        print("  python3 loading.py")

        print("\nTo enter the construct using Poetry, run:")
        print("  poetry install")
        print("  poetry run python loading.py")
        sys.exit(1)


def main() -> None:
    check_dependencies()

    import pandas as pd  # type: ignore
    import numpy as np  # type: ignore
    import matplotlib.pyplot as plt  # type: ignore

    print("\nAnalyzing Matrix data...")

    np.random.seed(42)
    time_cycles = np.arange(1000)

    base_signal = np.sin(time_cycles * 0.1) * 50
    ambient_noise = np.random.normal(0, 10, size=1000)
    anomalies = np.random.poisson(0.1, size=1000) * 150

    total_activity = base_signal + ambient_noise + anomalies

    df = pd.DataFrame({
        'Time': time_cycles,
        'Neural_Activity': total_activity
    })

    print(f"Processing {len(df)} data points...")

    df['Smoothed_Signal'] = df['Neural_Activity'].rolling(window=20).mean()
    critical_threshold = df['Neural_Activity'].quantile(0.98)
    df['Is_Glitch'] = df['Neural_Activity'] > critical_threshold

    print("Generating visualization...")

    plt.style.use('dark_background')
    plt.figure(figsize=(12, 6))

    plt.plot(df['Time'], df['Neural_Activity'],
             alpha=0.4, color='#00ff00', label='Raw Sensor Data')
    plt.plot(df['Time'], df['Smoothed_Signal'], color='#ffffff',
             linewidth=2, label='Smoothed Trend')

    glitches = df[df['Is_Glitch']]
    plt.scatter(glitches['Time'], glitches['Neural_Activity'], color='#800000',
                label='Detected Glitches', zorder=5)

    plt.title('MATRIX CONSTRUCT: Neural Activity Scanner', color='#00ff00',
              fontsize=14, fontweight='bold')
    plt.xlabel('Time Cycle')
    plt.ylabel('Activity Amplitude')
    plt.legend(loc='upper right')
    plt.grid(True, alpha=0.2, color='#00ff00', linestyle='--')

    output_filename = 'matrix_analysis.png'
    plt.tight_layout()
    plt.savefig(output_filename, facecolor='black')

    print("Analysis complete!")
    print(f"Results saved to: {output_filename}")


if __name__ == "__main__":
    main()

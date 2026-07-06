import numpy as np

valid_temps = []
total_lines = 0
rejected_count = 0

try:
    with open("sensor_data.txt", "r") as file:
        lines = file.readlines()
        header = lines[0]
        data_lines = lines[1:]
        
        for line in data_lines:
            total_lines += 1
            parts = line.strip().split(",")
            if len(parts) < 2:
                rejected_count += 1
                print("Warning: Invalid format or empty value.")
                continue
                
            try:
                temp_value = float(parts[1])
                valid_temps.append(temp_value)
            except ValueError:
                rejected_count += 1
                print(f"Warning: Could not convert '{parts[1]}' to float.")

except FileNotFoundError:
    print("Error: sensor_data.txt not found.")

temperatures = np.array(valid_temps)

valid_count = len(temperatures)
valid_percentage = (valid_count / total_lines) * 100

print("Total valid:", valid_count)
print("Total rejected:", rejected_count)
print("Valid percentage:", valid_percentage)

mean_val = np.mean(temperatures)
std_val = np.std(temperatures)
min_val = np.min(temperatures)
max_val = np.max(temperatures)

print("Mean:", mean_val)
print("Std Dev:", std_val)
print("Min:", min_val)
print("Max:", max_val)

outlier_mask = np.abs(temperatures - mean_val) > (2 * std_val)
clean_temps = temperatures[~outlier_mask]

outliers_count = np.sum(outlier_mask)
outliers_percentage = (outliers_count / valid_count) * 100

print("Outliers removed:", outliers_count)
print("Outliers percentage:", outliers_percentage)

final_mean = np.mean(clean_temps)
final_std = np.std(clean_temps)

try:
    with open("clean_data.txt", "w") as out_file:
        for t in clean_temps:
            out_file.write(f"{t:.2f}\n")
        
        out_file.write(f"Final Mean: {final_mean:.2f}\n")
        out_file.write(f"Final Std: {final_std:.2f}\n")
except PermissionError:
    print("Error: No permission to write clean_data.txt")

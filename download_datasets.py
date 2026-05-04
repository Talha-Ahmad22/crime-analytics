import os
import requests
import time
from tqdm import tqdm

def download_dataset(name, url, dest_folder, max_retries=10):
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)

    file_path = os.path.join(dest_folder, f"{name}.csv")
    
    # Check if file already exists to resume
    initial_pos = os.path.getsize(file_path) if os.path.exists(file_path) else 0
    mode = 'ab' if initial_pos > 0 else 'wb'

    print(f"\n--- Processing: {name} ---")
    if initial_pos > 0:
        print(f"Resuming from {initial_pos / (1024**2):.2f} MiB...")

    for attempt in range(max_retries):
        try:
            # Set the Range header to resume download
            headers = {'Range': f'bytes={initial_pos}-'} if initial_pos > 0 else {}
            
            # Use a longer timeout for slow connections
            response = requests.get(url, headers=headers, stream=True, timeout=30)
            
            # Check for success (200) or partial content (206)
            if response.status_code not in [200, 206]:
                if response.status_code == 416: # Range not satisfiable (file already complete)
                    print(f"File {name} already fully downloaded.")
                    return
                print(f"Server error {response.status_code} for {name}")
                return

            total_size = int(response.headers.get('content-length', 0)) + initial_pos
            
            with tqdm(total=total_size, unit='iB', unit_scale=True, 
                      desc=name, initial=initial_pos, leave=True) as pbar:
                
                with open(file_path, mode) as f:
                    for chunk in response.iter_content(chunk_size=1024 * 16): # 16KB chunks
                        if chunk:
                            f.write(chunk)
                            pbar.update(len(chunk))
            
            print(f"Successfully finished {name}.")
            break # Exit retry loop on success

        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
            initial_pos = os.path.getsize(file_path) if os.path.exists(file_path) else 0
            mode = 'ab'
            print(f"\nConnection lost. Retry {attempt+1}/{max_retries} in 5s...")
            time.sleep(5)
        except Exception as e:
            print(f"Critical error: {e}")
            break

# Configuration
target_dir = r"D:\Project_dataset"
datasets = {
    "Crimes_2001_to_Present": "https://data.cityofchicago.org/api/views/ijzp-q8t2/rows.csv?accessType=DOWNLOAD",
    "Police_Stations": "https://data.cityofchicago.org/api/views/z8bn-74gv/rows.csv?accessType=DOWNLOAD",
    "Arrests": "https://data.cityofchicago.org/api/views/dpt3-jri9/rows.csv?accessType=DOWNLOAD",
    "Violence_Reduction": "https://data.cityofchicago.org/api/views/gumc-mgzr/rows.csv?accessType=DOWNLOAD",
    "Sex_Offenders": "https://data.cityofchicago.org/api/views/vc9r-bqvy/rows.csv?accessType=DOWNLOAD"
}

if __name__ == "__main__":
    for name, url in datasets.items():
        download_dataset(name, url, target_dir)
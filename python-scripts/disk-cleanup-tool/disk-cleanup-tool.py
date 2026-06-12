import os
import logging
import shutil
import platform

# Set log level to INFO to see both status updates and errors in the console
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def clean_disk(threshold=80):
    try:

        system = platform.system()

        if system == "Windows":
            root_path = "C:\\"
            target_dir = os.environ.get("TEMP")
        else:
            root_path = "/"
            target_dir = "/tmp"
            
        # Fetch current disk usage percentage for the root partition
        usage = shutil.disk_usage(root_path)
        usage_percentage = (usage.used / usage.total) * 100
        
        # # Parse the second line of output, removing the '%' to allow for integer comparison
        if usage_percentage >= threshold:
            logging.info(f"Disk usage at {usage_percentage:.1f}%. Cleaning {target_dir}...")
            
            # Iterate through directory and delete only files (ignoring subfolders for safety)
            for file in os.listdir(target_dir):
                target_file = os.path.join(target_dir, file)

                try:
                    if os.path.isfile(target_file):
                        os.remove(target_file)

                except Exception as e:
                    logging.error(f"Could not delete {file}: {e}")

            logging.info("Cleanup Complete!")

        else:
            # Added an info log here so the user knows the script actually ran
            logging.info(f"Disk usage is safe at {usage_percentage:.1f}%.")

    except Exception as e:
        logging.error(f"An error occurred: {e}")

if __name__ == "__main__":
    clean_disk()
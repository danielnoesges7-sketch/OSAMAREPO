import os
import zipfile
import datetime
import shutil
import requests
import logging
from pathlib import Path

class FileManager:
    def __init__(self):
        self.logger = self._setup_logger()
        
    def _setup_logger(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('file_operations.log'),
                logging.StreamHandler()
            ]
        )
        return logging.getLogger(__name__)

    def extract_files(self, zip_path, extract_path=None):
        """
        Extract files from a ZIP archive
        Args:
            zip_path: Path to the ZIP file
            extract_path: Destination path (default is current directory)
        """
        try:
            if not extract_path:
                extract_path = os.path.dirname(zip_path)
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_path)
            
            self.logger.info(f'Successfully extracted {zip_path} to {extract_path}')
            return True
        except Exception as e:
            self.logger.error(f'Error extracting {zip_path}: {str(e)}')
            return False

    def compress_files(self, folder_path, zip_name=None):
        """
        Compress a folder into a ZIP archive
        Args:
            folder_path: Path to the folder to compress
            zip_name: Name for the ZIP file (default is folder name + timestamp)
        """
        try:
            if not zip_name:
                timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
                folder_name = os.path.basename(folder_path)
                zip_name = f'{folder_name}_{timestamp}.zip'

            with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
                for root, dirs, files in os.walk(folder_path):
                    for file in files:
                        file_path = os.path.join(root, file)
                        arcname = os.path.relpath(file_path, folder_path)
                        zipf.write(file_path, arcname)

            self.logger.info(f'Successfully compressed {folder_path} to {zip_name}')
            return True
        except Exception as e:
            self.logger.error(f'Error compressing {folder_path}: {str(e)}')
            return False

    def update_server(self, server_url, file_path):
        """
        Update server with a file
        Args:
            server_url: URL of the server
            file_path: Path to the file to upload
        """
        try:
            if not os.path.exists(file_path):
                raise FileNotFoundError(f'File not found: {file_path}')

            with open(file_path, 'rb') as f:
                files = {'file': f}
                response = requests.post(server_url, files=files)
                response.raise_for_status()

            self.logger.info(f'Successfully uploaded {file_path} to server')
            return True
        except Exception as e:
            self.logger.error(f'Error updating server with {file_path}: {str(e)}')
            return False


def main():
    """Main function demonstrating usage"""
    file_manager = FileManager()
    
    # Example usage
    print("File Compression Utility")
    print("1. Extract ZIP file")
    print("2. Compress folder")
    print("3. Update server")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ")
    
    if choice == '1':
        zip_path = input("Enter path to ZIP file: ")
        extract_path = input("Enter extraction path (or press Enter for default): ")
        if file_manager.extract_files(zip_path, extract_path if extract_path else None):
            print("Extraction successful!")
    
    elif choice == '2':
        folder_path = input("Enter folder path to compress: ")
        zip_name = input("Enter ZIP file name (or press Enter for default): ")
        if file_manager.compress_files(folder_path, zip_name if zip_name else None):
            print("Compression successful!")
    
    elif choice == '3':
        server_url = input("Enter server URL: ")
        file_path = input("Enter file path to upload: ")
        if file_manager.update_server(server_url, file_path):
            print("Server update successful!")
    
    elif choice == '4':
        print("Exiting...")
    
    else:
        print("Invalid choice!")

if __name__ == '__main__':
    main()
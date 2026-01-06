# Azure Data Project (CoinGecko → Azure Blob Storage)

Small ingestion script that fetches the current Bitcoin price from the CoinGecko API and uploads the payload as a JSON file into an Azure Blob Storage container using a simple Bronze-layer folder structure.


## Prerequisites

- Windows + PowerShell
- Python 3.13+
- An Azure Storage Account + access key
- A Blob container (example: `datalake`)
- Dependency manager: `uv`

## Configuration

Create a file named `.env` in the project root:

```properties
AZURE_STORAGE_ACCOUNT=your_storage_account_name
AZURE_STORAGE_KEY=your_storage_account_key
CONTAINER_NAME=your_container_name
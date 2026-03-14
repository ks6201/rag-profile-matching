# RAG Profile Matching 

## UML Class Diagram

![RAG Profile Matching  UML](docs/rpm.png)

---

## Requirements

### 1. Set the `OPENAI_API_KEY` Environment Variable

The application requires a valid Google or OpenAI API key.

#### macOS / Linux

```bash
export OPENAI_API_KEY="your_api_key_here"
```

#### Windows (PowerShell)

```powershell
setx OPENAI_API_KEY "your_api_key_here"
```

Restart your console.


# Dataset used:
https://www.kaggle.com/datasets/snehaanbhawal/resume-dataset

---

## Setup

### Clone the Repository

```bash
git clone https://github.com/ks6201/rag-profile-matching.git
```

```bash
cd rag-profile-matching
```

---

## Run the Application

### Recommended: Run Locally with `uv`

#### Additional Requirement (Local Only)

Install `uv`:

##### macOS / Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

##### Windows (PowerShell)

```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

Verify:

```bash
uv --version
```

Restart the terminal if necessary.

---

### Install Dependencies

```bash
uv sync
```

### Run

#### Ingestion Phase

```bash
uv run rpm-ingestion
```

#### Retrieval Phase

```bash
uv run rpm-retrieval
```
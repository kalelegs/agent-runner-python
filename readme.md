# Agent Executor 
This repo uses OpenAI SDK to run an agent. 

## ⚙️ Functionality
### Execute An Agent 




## 🔧 Local Setup

Make sure you have [`pyenv`](https://github.com/pyenv/pyenv) installed.

### Setup environment

```bash
#Application Host Details
HOST=0.0.0.0
PORT=8081
ENV="DEV"
OPENAI_API_KEY=<your_openai_api_key>
```

> Replace `<your_openai_api_key>` with your actual OpenAI API key.


### Install & Run
```bash
# Clone the repo and enter the directory
git clone <URL>

# Install correct Python version
pyenv install --skip-existing $(cat .python-version)

# Create & activate virtual environment
python -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run
python -m app.main
```

### Pycharm Setup (optional)
1. Open Interpreter Settings
   - Go to `File` > `Settings` (or `PyCharm` > `Settings` on macOS).
   - Navigate to `Project: <Your Project Name>` > `Python Interpreter`.
   - Select interpreter from `.venv` folder of the project.
2. Apply debug configurations
   - Go to `Run` > `Edit Configurations`.
   - Click the `+` icon to add a new configuration and select `Python`.
   - Name the configuration (e.g., `Run Agents`).
   - Set run type to "module".
   - Set the module to run as `app.main`.
   - Apply and save the configuration.
   - Now you can run or debug the application using this configuration.


## Layout
- `app/api/routes.py`: FastAPI routes.
- `app/api/v1/endpoints`: All v1 endpoints.
- `app/api/v1/endpoints/responses.py`: Agent Rresponse Controller -> this is the landing point for the agent execute request.
- `app/services/agent.py`: **Agent Service** -> this is where the agent execution logic lives. This is where magic happens.


## Sample Request
```bash
curl --request POST \
  --url http://localhost:8081/v1/agent/responses \
  --header 'content-type: application/json' \
  --data '{
  "query": "how are you?"
}'
```
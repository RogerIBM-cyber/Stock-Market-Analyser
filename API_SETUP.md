# API Key Setup Guide

## Setting up the Anthropic API Key

The Stock Analyzer uses the Anthropic API for AI-powered forecasting. You need to set up your API key to use this feature.

### Option 1: Set Environment Variable (Recommended)

#### On macOS/Linux:
```bash
# Temporary (current terminal session only)
export ANTHROPIC_API_KEY="your-api-key-here"

# Permanent (add to ~/.zshrc or ~/.bash_profile)
echo 'export ANTHROPIC_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

#### On Windows (PowerShell):
```powershell
# Temporary
$env:ANTHROPIC_API_KEY="your-api-key-here"

# Permanent
[System.Environment]::SetEnvironmentVariable('ANTHROPIC_API_KEY', 'your-api-key-here', 'User')
```

### Option 2: Use .env File

1. Create a file named `.env` in the project directory:
```bash
ANTHROPIC_API_KEY=your-api-key-here
```

2. The application will automatically load it when you run the program.

### Option 3: Enter at Runtime

If no API key is found, the program will prompt you to enter it when you start the application.

## Getting Your Anthropic API Key

1. Go to https://console.anthropic.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key and use one of the methods above

## Verifying Your Setup

After setting up your API key, verify it works:

```bash
python3 -c "import os; print('API Key found!' if os.getenv('ANTHROPIC_API_KEY') else 'API Key not found')"
```

## Troubleshooting

### "Model not found" Error
- Make sure your API key is valid and not expired
- Check that you have access to Claude models in your Anthropic account
- Verify your account has sufficient credits

### API Key Not Detected
- Make sure you've restarted your terminal after setting the environment variable
- Check for typos in the variable name (must be exactly `ANTHROPIC_API_KEY`)
- Ensure the .env file is in the correct directory

## Security Note

⚠️ Never commit your API key to version control! The `.env` file is already in `.gitignore` to prevent accidental commits.
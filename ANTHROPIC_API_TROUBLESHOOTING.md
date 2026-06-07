# Anthropic API Troubleshooting Guide

## Issue: "Error code: 404 - model not found"

If you're seeing this error when trying to use AI forecasting, it means your Anthropic API key cannot access the Claude models.

### Common Causes

1. **API Key Not Activated**
   - Your API key may need to be activated in the Anthropic Console
   - Visit: https://console.anthropic.com/

2. **No Credits/Billing**
   - Free tier accounts may have limited or no access
   - Check your account credits and billing status
   - Add payment method if needed

3. **Regional Restrictions**
   - Some regions may have limited model access
   - Check if your account has geographic restrictions

4. **Workspace/Organization Settings**
   - If using a workspace API key, check organization permissions
   - Ensure the workspace has model access enabled

5. **API Key Type**
   - Make sure you're using a valid API key (starts with `sk-ant-api`)
   - Don't use session tokens or other authentication methods

### How to Fix

#### Step 1: Verify Your API Key
1. Go to https://console.anthropic.com/
2. Log in to your account
3. Navigate to "API Keys" section
4. Verify your key is active and valid

#### Step 2: Check Account Status
1. In the Anthropic Console, check:
   - Account status (active/suspended)
   - Available credits
   - Billing information
2. Add payment method if required

#### Step 3: Test API Access
Run this test script:
```bash
python3 -c "
import anthropic
import os

client = anthropic.Anthropic(api_key='your-api-key-here')

try:
    response = client.messages.create(
        model='claude-3-haiku-20240307',
        max_tokens=10,
        messages=[{'role': 'user', 'content': 'Hi'}]
    )
    print('✓ API key works!')
    print(f'Response: {response.content[0].text}')
except Exception as e:
    print(f'✗ Error: {e}')
"
```

#### Step 4: Try Different Models
The application now automatically tries multiple models:
- claude-3-5-sonnet-20241022 (latest)
- claude-3-5-sonnet-20240620
- claude-3-opus-20240229
- claude-3-sonnet-20240229
- claude-3-haiku-20240307 (cheapest)

If all fail, there's an account-level issue.

### Alternative Solutions

#### Option 1: Get a New API Key
1. Create a new account at https://console.anthropic.com/
2. Get free credits for testing
3. Generate a new API key
4. Update your `.env` file

#### Option 2: Use Without AI Features
The application works without Claude AI:
- Statistical forecasting still works (ARIMA, Exponential Smoothing)
- Basic sentiment analysis works (uses Alpha Vantage scores)
- Only AI-powered analysis will be unavailable

To use without AI:
- Skip entering Anthropic API key when prompted
- Or remove/comment out `ANTHROPIC_API_KEY` from `.env`

#### Option 3: Contact Anthropic Support
If you believe your account should have access:
1. Visit https://support.anthropic.com/
2. Describe the issue
3. Include your account email (not API key!)
4. Ask about model access

### Checking Your Account

Visit the Anthropic Console and verify:

```
✓ Account Status: Active
✓ API Keys: At least one active key
✓ Credits: Available balance > $0
✓ Billing: Payment method added (if required)
✓ Models: Access to Claude 3 models
```

### Error Messages Explained

**"Error code: 404 - model not found"**
- The specific model doesn't exist for your account
- Try a different model or check account access

**"Error code: 401 - authentication error"**
- API key is invalid or expired
- Generate a new API key

**"Error code: 429 - rate limit"**
- Too many requests
- Wait a moment and try again

**"Error code: 500 - server error"**
- Anthropic service issue
- Try again later

### Still Not Working?

If you've tried everything above:

1. **Check Anthropic Status**
   - Visit https://status.anthropic.com/
   - Check for ongoing incidents

2. **Update the Library**
   ```bash
   pip install --upgrade anthropic
   ```

3. **Check Python Version**
   - Requires Python 3.7+
   - Run: `python3 --version`

4. **Review API Documentation**
   - https://docs.anthropic.com/

### Working Configuration Example

A working setup looks like this:

**.env file:**
```
ANTHROPIC_API_KEY=sk-ant-api03-xxxxxxxxxxxxx
```

**Test result:**
```bash
$ python3 test_api.py
✓ API key works!
✓ Model: claude-3-haiku-20240307
✓ Response received
```

### Getting Help

If you need assistance:
1. Check this guide first
2. Review the [API Setup Guide](API_SETUP.md)
3. Visit Anthropic documentation
4. Contact Anthropic support (for account issues)

---

**Note**: This is a third-party application. For Anthropic account and API issues, you must contact Anthropic directly at https://support.anthropic.com/
# API Keys Configuration Guide

This guide will help you configure API keys to enable AI-powered responses in the Math Tutor application.

## 🔑 Required API Keys

### 1. OpenAI API Key
- **Purpose**: AI chat assistant and problem solving
- **Cost**: Pay-per-use (very affordable for testing)
- **Get it**: [OpenAI Platform](https://platform.openai.com/)

### 2. WolframAlpha API Key
- **Purpose**: Advanced mathematical computations
- **Cost**: Free tier available (2000 queries/month)
- **Get it**: [WolframAlpha Developer Portal](https://developer.wolframalpha.com/)

## 📋 Step-by-Step Setup

### Step 1: Get OpenAI API Key

1. **Visit**: [OpenAI Platform](https://platform.openai.com/)
2. **Sign up/Login**: Create an account or log in
3. **Navigate**: Go to [API Keys](https://platform.openai.com/api-keys)
4. **Create Key**: Click "Create new secret key"
5. **Copy Key**: Save the key (starts with `sk-`)

### Step 2: Get WolframAlpha API Key

1. **Visit**: [WolframAlpha Developer Portal](https://developer.wolframalpha.com/)
2. **Sign up**: Create a free developer account
3. **Navigate**: Go to [My Apps](https://developer.wolframalpha.com/portal/myapps/)
4. **Get AppID**: Click "Get an AppID"
5. **Copy AppID**: Save the AppID

### Step 3: Configure in Django

#### Option A: Environment Variables (Recommended)

Create a `.env` file in the `math_tutor_backend` directory:

```bash
# .env file
OPENAI_API_KEY=sk-your-actual-openai-key-here
WOLFRAM_APP_ID=your-actual-wolfram-app-id-here
```

#### Option B: Direct Configuration

Edit `math_tutor_backend/math_tutor_backend/settings.py`:

```python
# Replace these lines:
OPENAI_API_KEY = 'sk-your-actual-openai-key-here'
WOLFRAM_APP_ID = 'your-actual-wolfram-app-id-here'
```

### Step 4: Install python-decouple (for .env support)

```bash
cd math_tutor_backend
pip install python-decouple
```

### Step 5: Update settings.py to use python-decouple

```python
from decouple import config

OPENAI_API_KEY = config('OPENAI_API_KEY', default='your-openai-api-key-here')
WOLFRAM_APP_ID = config('WOLFRAM_APP_ID', default='your-wolfram-app-id-here')
```

## 🧪 Testing API Keys

### Test OpenAI API Key:
```bash
curl -H "Authorization: Bearer YOUR_OPENAI_KEY" \
     -H "Content-Type: application/json" \
     -d '{"model": "gpt-3.5-turbo", "messages": [{"role": "user", "content": "Hello"}]}' \
     https://api.openai.com/v1/chat/completions
```

### Test WolframAlpha API Key:
```bash
curl "http://api.wolframalpha.com/v2/query?input=2+2&appid=YOUR_WOLFRAM_APP_ID&format=plaintext"
```

## 🚀 Expected Results

With API keys configured, you should see:

### **AI Chat Assistant:**
- Intelligent responses to math questions
- Context-aware conversations
- Step-by-step guidance

### **Problem Solving:**
- Advanced mathematical computations
- Symbolic algebra solutions
- Calculus, geometry, and statistics support

### **Enhanced Features:**
- Natural language problem understanding
- Complex equation solving
- Graph generation and analysis

## 💰 Cost Considerations

### **OpenAI API:**
- **GPT-3.5-turbo**: ~$0.002 per 1K tokens
- **Typical math problem**: ~$0.01-0.05
- **Free tier**: $5 credit for new accounts

### **WolframAlpha API:**
- **Free tier**: 2000 queries/month
- **Paid plans**: Starting at $5/month for more queries

## 🔒 Security Best Practices

1. **Never commit API keys** to version control
2. **Use environment variables** for production
3. **Rotate keys regularly**
4. **Monitor usage** to avoid unexpected charges
5. **Use least privilege** - only grant necessary permissions

## 🐛 Troubleshooting

### Common Issues:

#### **"Invalid API Key" Error:**
- Check key format (OpenAI keys start with `sk-`)
- Verify key is correctly set in environment
- Ensure no extra spaces or quotes

#### **"Rate Limit Exceeded":**
- Check your OpenAI usage limits
- Verify WolframAlpha monthly quota
- Consider upgrading plans if needed

#### **"API Not Responding":**
- Check internet connection
- Verify API endpoints are accessible
- Check for API service outages

### **Fallback Behavior:**
If API keys are not configured or fail, the application will:
- Use SymPy for basic symbolic computation
- Provide mock solutions with warnings
- Continue functioning with limited capabilities

## 📞 Support

- **OpenAI Support**: [OpenAI Help Center](https://help.openai.com/)
- **WolframAlpha Support**: [Developer Support](https://developer.wolframalpha.com/support/)
- **Math Tutor Issues**: Check the project documentation

---

**Note**: Start with the free tiers to test functionality before upgrading to paid plans.



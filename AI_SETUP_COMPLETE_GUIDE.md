# 🤖 Complete AI Setup Guide for Math Tutor

This guide will help you get API keys and set up AI-powered problem solving in your Math Tutor website.

## 🔑 Step 1: Get API Keys

### OpenAI API Key (For AI Chat & Problem Solving)

1. **Visit OpenAI Platform:**
   - Go to: https://platform.openai.com/
   - Sign up or log in with your email

2. **Create API Key:**
   - Navigate to: https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Name it "Math Tutor" or similar
   - Copy the key (starts with `sk-`)

3. **Free Credits:**
   - New accounts get **$5 free credits**
   - This covers approximately **1000-5000 math problems**
   - Very affordable for testing and development

### WolframAlpha API Key (For Advanced Math)

1. **Visit WolframAlpha Developer Portal:**
   - Go to: https://developer.wolframalpha.com/
   - Sign up for a free developer account

2. **Get AppID:**
   - Go to: https://developer.wolframalpha.com/portal/myapps/
   - Click "Get an AppID"
   - Copy the AppID (it's a string of letters and numbers)

3. **Free Tier:**
   - **2000 queries per month** free
   - Perfect for testing and small projects
   - No credit card required for free tier

## ⚙️ Step 2: Configure Environment Variables

### Option A: Using the .env File (Recommended)

The `.env` file has been created in your `math_tutor_backend` folder. Now you need to edit it with your actual API keys:

1. **Open the .env file** in your text editor
2. **Replace the placeholder values:**

```bash
# API Keys for Math Tutor
OPENAI_API_KEY=sk-your-actual-openai-key-here
WOLFRAM_APP_ID=your-actual-wolfram-app-id-here

# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
```

### Option B: Windows Environment Variables

Alternatively, you can set environment variables in Windows:

1. **Open System Properties:**
   - Press `Win + R`, type `sysdm.cpl`, press Enter
   - Click "Environment Variables"

2. **Add User Variables:**
   - Click "New" under User variables
   - Add these variables:
     - `OPENAI_API_KEY` = `sk-your-actual-key`
     - `WOLFRAM_APP_ID` = `your-actual-app-id`

## 🚀 Step 3: Start the Servers

### Start Django Backend:

```bash
cd math_tutor_backend
python manage.py runserver
```

### Start React Frontend (in another terminal):

```bash
cd math-tutor-frontend
npm start
```

## 🧪 Step 4: Test AI Features

### Test OpenAI Integration:

1. **Go to:** http://localhost:3000/solver
2. **Enter a problem:** "Solve for x: 2x + 5 = 13"
3. **Click Solve:** Should get AI-powered solution
4. **Try AI Chat:** Go to AI Assistant tab and ask questions

### Test WolframAlpha Integration:

1. **Try complex math:** "Find the derivative of x³ + 2x² - 5x + 1"
2. **Try statistics:** "What is the mean of 10, 20, 30, 40, 50?"
3. **Try geometry:** "Calculate the area of a circle with radius 5"

## 💰 Cost Information

| **Service** | **Free Tier** | **Paid Plans** |
|-------------|---------------|----------------|
| **OpenAI** | $5 credit for new accounts | ~$0.01-0.05 per problem |
| **WolframAlpha** | 2000 queries/month | $5/month for more queries |

### Typical Usage Costs:
- **Simple algebra problem:** ~$0.01
- **Complex calculus problem:** ~$0.03
- **AI chat message:** ~$0.005
- **100 problems per month:** ~$1-3

## 🎯 Expected Results

### With API Keys Configured:

#### **AI Chat Assistant:**
- ✅ Intelligent, context-aware responses
- ✅ Natural language understanding
- ✅ Step-by-step guidance
- ✅ Follow-up questions

#### **Problem Solving:**
- ✅ Advanced mathematical computations
- ✅ Symbolic algebra and calculus
- ✅ Statistics and probability
- ✅ Geometry and trigonometry
- ✅ Complex equation solving

#### **Enhanced Features:**
- ✅ Natural language problem input
- ✅ Automatic problem type detection
- ✅ Detailed step-by-step solutions
- ✅ Graph generation for equations

### Without API Keys (Current State):
- ⚠️ Basic SymPy calculations only
- ⚠️ Limited to simple algebra
- ⚠️ Mock AI responses
- ⚠️ No advanced math features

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
- Verify key is correctly set in .env file
- Ensure no extra spaces or quotes

#### **"Rate Limit Exceeded":**
- Check your OpenAI usage limits
- Verify WolframAlpha monthly quota
- Consider upgrading plans if needed

#### **"API Not Responding":**
- Check internet connection
- Verify API endpoints are accessible
- Check for API service outages

#### **Django Server Won't Start:**
- Ensure you're in the correct directory
- Activate virtual environment first
- Check for syntax errors in settings.py

### Fallback Behavior:
If API keys are not configured or fail:
- Uses SymPy for basic symbolic computation
- Provides mock solutions with warnings
- Continues functioning with limited capabilities

## 📞 Support Resources

- **OpenAI Support:** https://help.openai.com/
- **WolframAlpha Support:** https://developer.wolframalpha.com/support/
- **Django Documentation:** https://docs.djangoproject.com/
- **React Documentation:** https://reactjs.org/docs/

## 🎉 Success Indicators

You'll know the setup is working when:

1. **AI Chat responds intelligently** to math questions
2. **Problem solving provides detailed steps** with explanations
3. **Complex math problems** are solved correctly
4. **Natural language input** is understood and processed
5. **No "mock solution" warnings** appear

## 🚀 Next Steps

After successful setup:

1. **Test various problem types** (algebra, calculus, geometry)
2. **Try the AI chat assistant** for interactive help
3. **Test image upload** (OCR) functionality
4. **Export solutions** to PDF/text formats
5. **Deploy to production** when ready

---

**Remember:** Start with the free tiers to test functionality before upgrading to paid plans. The free tiers are usually sufficient for development and testing purposes.






# Math Tutor Integration Testing Guide

This guide helps you test all the functionality of the Math Tutor application to ensure everything is working correctly with the backend integration.

## Prerequisites

1. **Backend Running**: Ensure the Django backend is running on `http://localhost:8000`
2. **Frontend Running**: Ensure the React frontend is running on `http://localhost:3000`
3. **Database**: Make sure migrations are applied and database is set up

## Test Checklist

### ✅ 1. Backend API Health Check

```bash
curl http://localhost:8000/api/health/
```

Expected Response:
```json
{
  "status": "healthy",
  "message": "Math Tutor API is running"
}
```

### ✅ 2. Sample Problems API

```bash
curl http://localhost:8000/api/sample-problems/
```

Expected Response:
```json
{
  "success": true,
  "problems": [...]
}
```

### ✅ 3. Frontend - Math Problem Solving

**Test Steps:**
1. Navigate to `http://localhost:3000/solver`
2. Click on a sample problem (e.g., "Solve for x: 2x + 5 = 13")
3. Click "Solve Problem"
4. Verify:
   - Loading spinner appears
   - Solution steps are displayed in the right panel
   - Final answer is shown
   - Problem type and difficulty are displayed

**Expected Results:**
- ✅ Problem is sent to backend
- ✅ Solution is received and displayed
- ✅ Step-by-step solution is shown
- ✅ Final answer is highlighted

### ✅ 4. Frontend - OCR Image Upload

**Test Steps:**
1. In the Solver page, switch to "Upload Image" tab
2. Upload an image with handwritten math
3. Click "Solve Problem"
4. Verify:
   - OCR processes the image
   - Text is extracted
   - Problem is solved

**Expected Results:**
- ✅ Image is uploaded successfully
- ✅ OCR extracts text from image
- ✅ Extracted problem is solved
- ✅ Solution is displayed

### ✅ 5. Frontend - Graph Generation

**Test Steps:**
1. Solve a problem with variables (e.g., "y = x² - 4")
2. Click on "Graphs" tab
3. Verify:
   - Graph is displayed
   - Interactive features work (zoom, pan)
   - Download button works

**Expected Results:**
- ✅ Graph data is received from backend
- ✅ Plotly graph is rendered
- ✅ Interactive features work
- ✅ Download functionality works

### ✅ 6. Frontend - AI Chat Assistant

**Test Steps:**
1. Solve a problem first
2. Click on "AI Assistant" tab
3. Send a message (e.g., "Can you explain step 2?")
4. Verify:
   - User message appears immediately
   - AI response is received
   - Chat history is maintained

**Expected Results:**
- ✅ Messages are sent to backend chat API
- ✅ AI responses are received and displayed
- ✅ Chat history is maintained
- ✅ Context from current problem is used

### ✅ 7. Frontend - Export Functionality

**Test Steps:**
1. Solve a problem
2. Click on "Export" tab
3. Try different export formats:
   - PDF export
   - Text export
   - LaTeX export
   - Graph image export
4. Verify:
   - Export requests are sent to backend
   - Files are downloaded
   - Copy to clipboard works

**Expected Results:**
- ✅ Export requests are sent to backend
- ✅ Files are generated and downloaded
- ✅ Copy to clipboard works
- ✅ All export formats work

### ✅ 8. Frontend - Problem Type Selection

**Test Steps:**
1. In the Solver, select different problem types
2. Enter a problem and solve
3. Verify:
   - Selected problem type is highlighted
   - Problem type is sent to backend
   - Backend receives the correct type

**Expected Results:**
- ✅ Problem type selection is functional
- ✅ Selected type is sent to backend
- ✅ Backend processes the correct type

### ✅ 9. Frontend - Error Handling

**Test Steps:**
1. Try solving with empty input
2. Try uploading invalid file types
3. Disconnect backend and try operations
4. Verify:
   - Appropriate error messages are shown
   - UI doesn't break
   - Recovery options are provided

**Expected Results:**
- ✅ Validation errors are shown
- ✅ Network errors are handled gracefully
- ✅ User-friendly error messages
- ✅ Recovery mechanisms work

### ✅ 10. Frontend - Responsive Design

**Test Steps:**
1. Test on different screen sizes
2. Test on mobile devices
3. Verify:
   - Layout adapts correctly
   - All features are accessible
   - Touch interactions work

**Expected Results:**
- ✅ Responsive design works on all devices
- ✅ Mobile navigation works
- ✅ Touch interactions are smooth

## API Endpoint Testing

### Test Solve Problem API

```bash
curl -X POST http://localhost:8000/api/solve/ \
  -H "Content-Type: application/json" \
  -d '{
    "problem_text": "Solve for x: 2x + 5 = 13",
    "problem_type": "algebra",
    "session_id": "test_session"
  }'
```

### Test OCR API

```bash
curl -X POST http://localhost:8000/api/ocr/ \
  -F "image=@path/to/test/image.png" \
  -F "session_id=test_session"
```

### Test Chat API

```bash
curl -X POST http://localhost:8000/api/chat/ \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Can you explain this step?",
    "session_id": "test_session",
    "problem_id": 1
  }'
```

### Test Graph API

```bash
curl -X POST http://localhost:8000/api/graph/ \
  -H "Content-Type: application/json" \
  -d '{
    "equation": "y = x² - 4",
    "type": "2D"
  }'
```

### Test Export API

```bash
curl -X POST http://localhost:8000/api/export/ \
  -H "Content-Type: application/json" \
  -d '{
    "problem_id": 1,
    "export_type": "pdf",
    "session_id": "test_session"
  }'
```

## Troubleshooting

### Common Issues

1. **CORS Errors**: Check if backend CORS settings include frontend URL
2. **API Connection Failed**: Verify backend is running and accessible
3. **Graph Not Displaying**: Check browser console for Plotly errors
4. **Export Not Working**: Verify backend export service is configured
5. **Chat Not Responding**: Check OpenAI API key configuration

### Debug Steps

1. Check browser developer tools console for errors
2. Check network tab for failed API requests
3. Check backend logs for server errors
4. Verify environment variables are set correctly
5. Test API endpoints directly with curl or Postman

## Success Criteria

All tests should pass with:
- ✅ No console errors
- ✅ All API calls successful
- ✅ All UI interactions working
- ✅ All features functional
- ✅ Responsive design working
- ✅ Error handling working

## Performance Testing

1. **Load Testing**: Test with multiple simultaneous users
2. **Large Problems**: Test with complex mathematical expressions
3. **Large Images**: Test OCR with high-resolution images
4. **Long Chat Sessions**: Test AI assistant with extended conversations

---

**Note**: This testing guide ensures that the Math Tutor application is fully functional with proper backend integration. All mockup elements have been replaced with real API calls and the application should work seamlessly in production.






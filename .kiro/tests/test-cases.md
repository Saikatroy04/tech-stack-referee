# Test Cases for AWS Deployment Referee

## Functional Tests

### Test 1: Form Validation
- **Input**: Leave all fields empty, click submit
- **Expected**: Error messages appear, form doesn't submit
- **Status**: ✅ Pass / ❌ Fail

### Test 2: Successful Submission
- **Input**: Fill all 5 fields, click submit
- **Expected**: Loading animation → Results appear
- **Status**: ✅ Pass / ❌ Fail

### Test 3: Dynamic Content
- **Input**: Different combinations of inputs
- **Expected**: Different summaries and analyses
- **Status**: ✅ Pass / ❌ Fail

### Test 4: Neutral Language
- **Check**: No "best option", "recommended", "you should"
- **Expected**: Only conditional "best fit when..." language
- **Status**: ✅ Pass / ❌ Fail

## Edge Cases

### Test 5: Rapid Resubmission
- **Input**: Submit form multiple times quickly
- **Expected**: Previous results cleared, new results shown
- **Status**: ✅ Pass / ❌ Fail

### Test 6: Browser Compatibility
- **Browsers**: Chrome, Firefox, Edge, Safari
- **Expected**: Works on all modern browsers
- **Status**: 
  - Chrome: ✅ Pass / ❌ Fail
  - Firefox: ✅ Pass / ❌ Fail
  - Edge: ✅ Pass / ❌ Fail
  - Safari: ✅ Pass / ❌ Fail

### Test 7: Mobile Responsiveness
- **Devices**: Phone, Tablet, Desktop
- **Expected**: Layout adapts correctly
- **Status**: ✅ Pass / ❌ Fail

## Performance Tests

### Test 8: Load Time
- **Expected**: Page loads in < 2 seconds
- **Actual**: ___ seconds
- **Status**: ✅ Pass / ❌ Fail

### Test 9: Comparison Generation
- **Expected**: Results appear within 2 seconds
- **Actual**: ___ seconds
- **Status**: ✅ Pass / ❌ Fail

---
Last tested: ___________

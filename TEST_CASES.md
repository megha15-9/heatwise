# HeatWise AI - Test Cases

## Test Case 1: High Heat Risk

### Input
- NDVI: 0.2
- Building Density: 0.8
- Road Density: 0.7
- Water Distance: 4 km
- Budget: 800000
- Current Temperature: 44°C

### Expected Output
- Heat Score: High
- Risk Level: Critical
- Priority Score: High
- Cooling Recommendation Generated
- Budget Allocation Generated

**Status:** ✅ Passed

---

## Test Case 2: Medium Heat Risk

### Input
- NDVI: 0.5
- Building Density: 0.5
- Road Density: 0.4
- Water Distance: 2 km
- Budget: 500000
- Current Temperature: 39°C

### Expected Output
- Heat Score: Moderate
- Risk Level: Moderate
- Budget Plan Generated
- Recommendations Generated

**Status:** ✅ Passed

---

## Test Case 3: Low Heat Risk

### Input
- NDVI: 0.8
- Building Density: 0.2
- Road Density: 0.2
- Water Distance: 1 km
- Budget: 300000
- Current Temperature: 32°C

### Expected Output
- Heat Score: Low
- Risk Level: Low
- Priority Score: Low
- Cooling Simulation Generated

**Status:** ✅ Passed

---

## API Testing

| Endpoint | Status |
|----------|--------|
| / | ✅ Passed |
| /analyze | ✅ Passed |
| /budget | ✅ Passed |
| /simulate | ✅ Passed |
| /priority | ✅ Passed |
| /full-analysis | ✅ Passed |

---

## Frontend Testing

- React UI Loaded Successfully ✅
- Backend Connected Successfully ✅
- API Response Displayed Successfully ✅
- Charts Rendered Successfully ✅
- Recommendations Displayed Successfully ✅

---

## Overall Result

**Project Status:** ✅ All Test Cases Passed

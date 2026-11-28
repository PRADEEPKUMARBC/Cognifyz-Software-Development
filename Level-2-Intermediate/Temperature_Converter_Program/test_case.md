
# 🧪 Test Cases – Temperature Converter

## 📌 Project Name
Temperature Converter

## 🎯 Testing Objective

To verify that the temperature converter correctly converts Celsius to Fahrenheit and Fahrenheit to Celsius and handles invalid menu choices.

## 🧪 Test Cases

| Test Case ID | Conversion | Input | Expected Output |
|---|---|---|---|
| TC01 | Celsius to Fahrenheit | 0 | 32.0 |
| TC02 | Celsius to Fahrenheit | 100 | 212.0 |
| TC03 | Celsius to Fahrenheit | 37 | 98.6 |
| TC04 | Celsius to Fahrenheit | -40 | -40.0 |
| TC05 | Fahrenheit to Celsius | 32 | 0.0 |
| TC06 | Fahrenheit to Celsius | 212 | 100.0 |
| TC07 | Fahrenheit to Celsius | 98.6 | 37.0 |
| TC08 | Fahrenheit to Celsius | -40 | -40.0 |
| TC09 | Invalid menu choice | 5 | Invalid choice! Please select 1 or 2. |
| TC10 | Invalid menu choice | 0 | Invalid choice! Please select 1 or 2. |

## 🔍 Detailed Test Scenarios

### TC01: Convert 0°C to Fahrenheit

**Input:**
```text
Choice: 1
Celsius: 0
```

**Expected Output:**
```text
Temperature in Fahrenheit: 32.0
```

**Status:** Pass (after execution)

### TC02: Convert 100°C to Fahrenheit

**Input:**
```text
Choice: 1
Celsius: 100
```

**Expected Output:**
```text
Temperature in Fahrenheit: 212.0
```

**Status:** Pass (after execution)

### TC03: Convert 37°C to Fahrenheit

**Input:**
```text
Choice: 1
Celsius: 37
```

**Expected Output:**
```text
Temperature in Fahrenheit: 98.6
```

**Status:** Pass (after execution)

### TC04: Convert -40°C to Fahrenheit

**Input:**
```text
Choice: 1
Celsius: -40
```

**Expected Output:**
```text
Temperature in Fahrenheit: -40.0
```

**Status:** Pass (after execution)

### TC05: Convert 32°F to Celsius

**Input:**
```text
Choice: 2
Fahrenheit: 32
```

**Expected Output:**
```text
Temperature in Celsius: 0.0
```

**Status:** Pass (after execution)

### TC06: Convert 212°F to Celsius

**Input:**
```text
Choice: 2
Fahrenheit: 212
```

**Expected Output:**
```text
Temperature in Celsius: 100.0
```

**Status:** Pass (after execution)

### TC07: Convert 98.6°F to Celsius

**Input:**
```text
Choice: 2
Fahrenheit: 98.6
```

**Expected Output:**
```text
Temperature in Celsius: 37.0
```

**Status:** Pass (after execution)

### TC08: Convert -40°F to Celsius

**Input:**
```text
Choice: 2
Fahrenheit: -40
```

**Expected Output:**
```text
Temperature in Celsius: -40.0
```

**Status:** Pass (after execution)

### TC09: Invalid Menu Choice

**Input:**
```text
Choice: 5
```

**Expected Output:**
```text
Invalid choice! Please select 1 or 2.
```

**Status:** Pass (after execution)

## 📊 Testing Summary

| Category | Count |
|---|---:|
| Total Test Cases | 10 |
| Valid Conversion Cases | 8 |
| Invalid Input Cases | 2 |

**Note:** Update the test status to PASS or FAIL after actually executing each test case.

## ✅ Conclusion

The test cases cover both conversion directions, positive and negative temperatures, decimal values, and invalid menu choices.

The program is expected to produce accurate temperature conversion results using the standard mathematical formulas.

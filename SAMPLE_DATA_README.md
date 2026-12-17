# Sample Data for RupeeRadar Testing

## Files Included

### 1. **sample_data.csv** (Main Test Dataset)
A realistic bank statement CSV with 3+ months of transaction data from a working professional in India.

**Format:**
```
Date,Description,Amount,Type,Balance
YYYY-MM-DD,Transaction Description,XXXXXX,CREDIT/DEBIT,XXXXXX
```

**Columns:**
- **Date:** Transaction date
- **Description:** Transaction merchant/description (messy, real-world format)
- **Amount:** Transaction amount in rupees
- **Type:** CREDIT or DEBIT
- **Balance:** Account balance after transaction

**Sample Transaction Categories Included:**
✅ **Salary:** Monthly salary deposits (₹125,000)  
✅ **Rent:** Recurring monthly rent (₹25,000)  
✅ **Subscriptions:** Netflix, Zee5, Amazon Prime (₹99-₹499)  
✅ **Food & Dining:** Swiggy, Zomato, restaurants (₹450-₹3,500)  
✅ **Shopping:** Amazon, Flipkart, Nykaa (₹2,200-₹8,900)  
✅ **Bills:** Electricity, water, phone (₹599-₹2,100)  
✅ **EMI:** Insurance EMI (₹3,000 monthly)  
✅ **Travel:** Metro, Uber, Petrol (₹450-₹2,000)  
✅ **Healthcare:** Doctor visits (₹1,500)  
✅ **Fitness:** Gym membership (₹1,500)  
✅ **Transfers:** Savings account transfers (₹10,000)

## How to Use

1. **Upload via UI:** Use the RupeeRadar dashboard to upload `sample_data.csv`
2. **Expected Processing:**
   - Transactions will be parsed and structured
   - Categories auto-assigned (Food, Bills, Subscriptions, etc.)
   - Recurring payments detected (subscriptions, rent, EMI)
   - Metrics calculated (total spend, savings, top categories)
   - Insights generated

## Expected Insights

The app should identify:
- **Total Monthly Spend:** ~₹15,000-₹20,000
- **Top Category:** Bills & Utilities
- **Recurring Payments:** Rent, Subscriptions, Phone Bill, Insurance EMI
- **Savings Pattern:** ~₹90,000/month net savings
- **Subscription Drain:** ₹495/month on streaming services

## Testing Tips

✓ Check if subscriptions are correctly identified as recurring  
✓ Verify rent (₹25,000) categorizes correctly  
✓ Test if salary deposits are excluded from expense calculations  
✓ Validate category distribution across dashboards  
✓ Check if top transactions show correctly

---

**Note:** This is anonymized sample data suitable for testing. You can duplicate and modify this CSV to create variations or larger datasets for stress testing.

---
name: currency-preference
description: Expense Tracker uses INR (Indian Rupee) instead of USD for all currency display
metadata:
  type: project
  priority: 1
---

The expense tracker application is configured to use INR (Indian Rupee / Indian Peso) as the default currency unit instead of USD for all transactions and financial displays.

**Why:** The target audience is in India where INR is the local currency, making it more relevant for users logging their own expenses without manual conversion.

**How to apply:** All currency displays in templates, API responses, and database values should be formatted in INR (₹ or Rs.) rather than USD ($). Any hardcoded currency codes or display text showing USD/US Dollar should reference INR instead.
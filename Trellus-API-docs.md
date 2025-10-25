# Trellus API Documentation

Complete API documentation for Trellus analytics platform with ready-to-use cURL examples.

---

## 📋 Table of Contents

1. [Authentication](#authentication)
2. [Base URL](#base-url)
3. [Important Notes](#important-notes)
4. [API Endpoints](#api-endpoints)
   - [Get Visible Accounts](#1-get-visible-accounts)
   - [Metric Details V6](#2-metric-details-v6)
   - [Custom Definitions](#3-custom-definitions)
5. [Filter Examples](#filter-examples)
6. [Complete Use Cases](#complete-use-cases)

---

## 🔐 Authentication

All API requests require an API key passed as a **JSON-stringified header**.

```bash
-H 'api_key: "YOUR_API_KEY_HERE"'
```

**Important:** The API key must be wrapped in quotes and JSON-stringified (double-quoted).

---

## 🌐 Base URL

```
https://api.trellus.ai
```

---

## ⚠️ Important Notes

### Special Header Format
Trellus API uses a **unique parameter passing method**:
- All parameters are passed as **HTTP headers**
- Each parameter must be **JSON-stringified**
- All requests use **GET method**
- Content-Type must be `text/plain`

### Time Format
- All timestamps are in **microseconds** (not milliseconds)
- To convert JavaScript Date to microseconds: `Date.now() * 1000`

### Example Header Format
```bash
-H 'api_key: "YOUR_API_KEY_HERE"'
-H 'start: "1729641600000000"'
-H 'filters: "[[{\"column_name\":\"stage\",\"operator\":\"EQ\"}]]"'
```

---

## 📡 API Endpoints

---

## 1. Get Visible Accounts

**Get list of all users/team members who can make calls.**

### Endpoint
```
GET https://api.trellus.ai/get-visible-accounts
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| api_key | string | Yes | Your API authentication key |
| team_id | string | No | Specific team ID (omit for default team) |

### cURL Example - Basic

```bash
curl -X GET "https://api.trellus.ai/get-visible-accounts" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"'
```

### cURL Example - With Team ID

```bash
curl -X GET "https://api.trellus.ai/get-visible-accounts" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'team_id: "team_123456"'
```

### Response Example

```json
{
  "users": [
    {
      "user_id": "user_001",
      "user_name": "John Doe",
      "can_dial": true,
      "team_is_active": true,
      "email": "john@example.com"
    },
    {
      "user_id": "user_002",
      "user_name": "Jane Smith",
      "can_dial": true,
      "team_is_active": true,
      "email": "jane@example.com"
    }
  ],
  "team": {
    "team_id": "team_123",
    "team_name": "Sales Team Alpha"
  }
}
```

---

## 2. Metric Details V6

**Get call/session metrics with filtering and aggregation.**

### Endpoint
```
GET https://api.trellus.ai/metric-details-v6
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| api_key | string | Yes | Your API authentication key |
| start | number | Yes | Start timestamp in microseconds |
| end | number | Yes | End timestamp in microseconds |
| aggregate | string | Yes | Aggregation type: "COUNT" or "SUM" |
| column_name | string | Yes | Column to aggregate |
| table | string | Yes | Database table name |
| group_by_columns | array | No | Columns to group by (usually ["resource_id"]) |
| filters | array | No | Filter conditions (see Filter Examples) |
| team_id | string | No | Specific team ID |

### Available Tables

- `SESSIONS_V2` - Basic session information
- `SESSION_METRICS` - Call metrics and stages
- `CALL_METRICS` - Call-specific data
- `PROSPECT_INFO` - Customer/prospect information

### Available Aggregations

- `COUNT` - Count records
- `SUM` - Sum numeric values

---

### cURL Example 1: Total Dials (All Calls)

**Count all sessions for each user in the last 24 hours**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[]"'
```

**Response:**
```json
[
  ["user_001", 45],
  ["user_002", 32],
  ["user_003", 28]
]
```
*Format: [user_id, count]*

---

### cURL Example 2: Connected Calls Only

**Count calls where someone answered (live_duration > 0)**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":0}]]"'
```

**Response:**
```json
[
  ["user_001", 12],
  ["user_002", 8],
  ["user_003", 15]
]
```

---

### cURL Example 3: Outbound Calls Only

**Count only outbound calls (is_inbound = false)**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"is_inbound\",\"table\":\"CALL_METRICS\",\"operator\":\"EQ\",\"value_safe\":false}]]"'
```

---

### cURL Example 4: Pitch Calls

**Count calls where pitch was delivered (stage in PITCHED/CONVERSATION/BOOKED AND duration > 60 seconds)**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"stage\",\"table\":\"SESSION_METRICS\",\"operator\":\"IN\",\"value_safe\":[\"PITCHED\",\"CONVERSATION\",\"BOOKED\"]},{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":60}]]"'
```

---

### cURL Example 5: Conversation Calls

**Count real conversations (stage in CONVERSATION/BOOKED AND duration > 90 seconds)**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"stage\",\"table\":\"SESSION_METRICS\",\"operator\":\"IN\",\"value_safe\":[\"CONVERSATION\",\"BOOKED\"]},{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":90}]]"'
```

---

### cURL Example 6: Booked Meetings

**Count meetings that were booked (stage = BOOKED)**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"stage\",\"table\":\"SESSION_METRICS\",\"operator\":\"IN\",\"value_safe\":[\"BOOKED\"]}]]"'
```

---

### cURL Example 7: Total Call Duration (SUM)

**Sum total call duration for each user**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "SUM"' \
  -H 'column_name: "call_duration"' \
  -H 'table: "CALL_METRICS"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[]"'
```

**Response:**
```json
[
  ["user_001", 12450],
  ["user_002", 8920],
  ["user_003", 15670]
]
```
*Format: [user_id, total_seconds]*

---

### cURL Example 8: Average Call Duration (Ratio)

**Calculate average call duration per user**

**Step 1: Get total duration (numerator)**
```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "SUM"' \
  -H 'column_name: "live_duration"' \
  -H 'table: "SESSION_METRICS"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":0}]]"'
```

**Step 2: Get call count (denominator)**
```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":0}]]"'
```

**Then calculate:** total_duration / call_count = average_duration

---

### cURL Example 9: Multiple Filters (AND condition)

**Count calls that are BOTH outbound AND connected**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"is_inbound\",\"table\":\"CALL_METRICS\",\"operator\":\"EQ\",\"value_safe\":false},{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":0}]]"'
```

---

### cURL Example 10: With Team ID

**Get metrics for a specific team**

```bash
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'team_id: "team_123456"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[]"'
```

---

## 3. Custom Definitions

**Get custom stage definitions configured by the team.**

### Endpoint
```
GET https://api.trellus.ai/custom-definitions
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| api_key | string | Yes | Your API authentication key |
| team_id | string | Yes | Team ID to get definitions for |
| definition_type | string | Yes | Type of definition (use "STAGE_CONFIG_V2") |

### cURL Example

```bash
curl -X GET "https://api.trellus.ai/custom-definitions" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'team_id: "team_123456"' \
  -H 'definition_type: "STAGE_CONFIG_V2"'
```

### Response Example

```json
{
  "options": [
    {
      "label": "Dial",
      "filter": []
    },
    {
      "label": "Connect",
      "filter": [[{
        "column_name": "live_duration",
        "table": "SESSION_METRICS",
        "operator": "GT",
        "value_safe": 0
      }]]
    }
  ],
  "cumulative": true
}
```

---

## 🔍 Filter Examples

### Filter Structure

```javascript
{
  "column_name": "field_name",      // Column to filter on
  "table": "TABLE_NAME",            // Which table
  "operator": "GT|EQ|IN",           // Comparison operator
  "value_safe": value               // Value to compare
}
```

### Filter Operators

| Operator | Description | Example |
|----------|-------------|---------|
| `GT` | Greater Than | `duration > 60` |
| `EQ` | Equals | `stage = "BOOKED"` |
| `IN` | In List | `stage IN ["PITCHED", "BOOKED"]` |

### AND vs OR Logic

**AND Logic** - All filters in same array must match:
```json
[[filter1, filter2]]
```

**OR Logic** - Any filter can match:
```json
[[filter1], [filter2]]
```

### Common Filter Combinations

#### 1. Connected Calls
```json
[[{
  "column_name": "live_duration",
  "table": "SESSION_METRICS",
  "operator": "GT",
  "value_safe": 0
}]]
```

#### 2. Outbound Only
```json
[[{
  "column_name": "is_inbound",
  "table": "CALL_METRICS",
  "operator": "EQ",
  "value_safe": false
}]]
```

#### 3. Specific Stages
```json
[[{
  "column_name": "stage",
  "table": "SESSION_METRICS",
  "operator": "IN",
  "value_safe": ["PITCHED", "CONVERSATION", "BOOKED"]
}]]
```

#### 4. Duration Range
```json
[[{
  "column_name": "live_duration",
  "table": "SESSION_METRICS",
  "operator": "GT",
  "value_safe": 60
}]]
```

#### 5. Multiple Conditions (AND)
```json
[[
  {
    "column_name": "stage",
    "table": "SESSION_METRICS",
    "operator": "IN",
    "value_safe": ["CONVERSATION", "BOOKED"]
  },
  {
    "column_name": "live_duration",
    "table": "SESSION_METRICS",
    "operator": "GT",
    "value_safe": 90
  }
]]
```

#### 6. OR Conditions
```json
[
  [{
    "column_name": "is_inbound",
    "table": "CALL_METRICS",
    "operator": "EQ",
    "value_safe": false
  }],
  [{
    "column_name": "is_inbound",
    "table": "CALL_METRICS",
    "operator": "EQ",
    "value_safe": null
  }]
]
```

---

## 📊 Complete Use Cases

### Use Case 1: Daily Sales Dashboard

**Get all key metrics for today**

```bash
# 1. Total Dials
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[]"'

# 2. Connects
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":0}]]"'

# 3. Meetings Booked
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"stage\",\"table\":\"SESSION_METRICS\",\"operator\":\"IN\",\"value_safe\":[\"BOOKED\"]}]]"'
```

---

### Use Case 2: Calculate Connect Rate

```bash
# Step 1: Get total dials (denominator)
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[]"'

# Step 2: Get connects (numerator)
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729555200000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[[{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":0}]]"'

# Calculate: connects / total_dials * 100 = connect_rate%
```

---

### Use Case 3: Week-over-Week Comparison

```bash
# This Week
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1729468800000000"' \
  -H 'end: "1729641600000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[]"'

# Last Week
curl -X GET "https://api.trellus.ai/metric-details-v6" \
  -H "Content-Type: text/plain" \
  -H 'api_key: "YOUR_API_KEY_HERE"' \
  -H 'start: "1728864000000000"' \
  -H 'end: "1729036800000000"' \
  -H 'aggregate: "COUNT"' \
  -H 'column_name: "session_id"' \
  -H 'table: "SESSIONS_V2"' \
  -H 'group_by_columns: "[\"resource_id\"]"' \
  -H 'filters: "[]"'
```

---

## 🛠️ Utility Functions

### Convert Date to Microseconds (JavaScript)

```javascript
function dateToMicroseconds(date) {
  return date.getTime() * 1000;
}

// Example
const start = dateToMicroseconds(new Date('2024-10-22'));
const end = dateToMicroseconds(new Date('2024-10-23'));

console.log(start); // 1729555200000000
console.log(end);   // 1729641600000000
```

### Generate Date Range

```javascript
function getLast24Hours() {
  const end = new Date();
  const start = new Date(Date.now() - 24 * 60 * 60 * 1000);
  
  return {
    start: start.getTime() * 1000,
    end: end.getTime() * 1000
  };
}

function getLast7Days() {
  const end = new Date();
  const start = new Date(Date.now() - 7 * 24 * 60 * 60 * 1000);
  
  return {
    start: start.getTime() * 1000,
    end: end.getTime() * 1000
  };
}
```

### Build Filter JSON

```javascript
function buildFilter(columnName, table, operator, value) {
  return JSON.stringify([[{
    column_name: columnName,
    table: table,
    operator: operator,
    value_safe: value
  }]]);
}

// Example
const filter = buildFilter('live_duration', 'SESSION_METRICS', 'GT', 0);
// Result: "[[{\"column_name\":\"live_duration\",\"table\":\"SESSION_METRICS\",\"operator\":\"GT\",\"value_safe\":0}]]"
```

---

## 🎯 Quick Reference

### Available Tables
- `SESSIONS_V2` - Session records
- `SESSION_METRICS` - Call metrics
- `CALL_METRICS` - Call details
- `PROSPECT_INFO` - Customer data

### Available Columns

**SESSIONS_V2:**
- `session_id`
- `resource_id` (user ID)

**SESSION_METRICS:**
- `stage` (PITCHED, CONVERSATION, BOOKED)
- `live_duration` (seconds)

**CALL_METRICS:**
- `call_duration` (seconds)
- `is_inbound` (boolean)

### Stage Values
- `PITCHED`
- `CONVERSATION`
- `BOOKED`

### Common Thresholds
- Connected: `live_duration > 0`
- Pitch: `live_duration > 60`
- Conversation: `live_duration > 90`

---

## 📞 Support

For additional help or questions:
- Documentation: Check Trellus platform documentation
- API Issues: Contact Trellus support team

---

## 📝 Notes

1. **Always JSON-stringify** all parameter values in headers
2. **Use microseconds** for all timestamps
3. **Escape Unicode** characters in filter JSON
4. **Group by resource_id** to get per-user metrics
5. **Multiple filters** in same array = AND logic
6. **Multiple arrays** of filters = OR logic

---

**Last Updated:** October 2024  
**API Version:** v6

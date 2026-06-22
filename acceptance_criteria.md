```markdown
# Acceptance Criteria for the VDI API: `mmsMarkets` Management

## Category: Happy Path

### Criterion 1: Market Update Success
- **Given** a POST request to `[consumerHost]/VDIdataExchange/mmsMarkets/1.1/{requestId}`
- **When** all required header and payload fields are valid
- **Then** the server should return a response with `success: true`, `statusCode: 0`, and an HTTP status code of `200 OK`

### Criterion 2: State Retrieval Success
- **Given** a GET request to `[consumerHost]/VDIgetState/{requestId}`
- **When** the `requestId` exists and the transaction is processed
- **Then** the server should return the current status with `success: true` in the `vdiTransactionState`

## Category: Validation

### Criterion 1: Required Header Fields Validation
- **Given** a POST request to `[consumerHost]/VDIdataExchange/mmsMarkets/1.1/{requestId}`
- **When** any required header field such as `vdiVersion`, `vdiType`, `partnerUid`, `applicationId`, `operatorId`, `requestId`, `correlationId`, or `transactionDtm` is missing
- **Then** the server should return a `success: false` with a `statusCode` indicating validation failure

### Criterion 2: vdiVersion Validation
- **Given** a POST request to `[consumerHost]/VDIdataExchange/mmsMarkets/{vdiVersion}/{requestId}`
- **When** `vdiVersion` is not "1.1"
- **Then** the server should return a `success: false` with `statusCode` indicating an unsupported version error

### Criterion 3: vdiType Validation
- **Given** a POST request to `[consumerHost]/VDIdataExchange/{vdiType}/1.1/{requestId}`
- **When** `vdiType` is not "mmsMarkets"
- **Then** the server should return a `success: false` with `statusCode` indicating an unsupported type error

### Criterion 4: Catalog Type Validation
- **Given** a POST request with an `mmsMarkets` payload
- **When** `catalogType` is not "Full" or "Partial"
- **Then** the server should return a `success: false` with `statusCode` indicating an invalid catalog type

### Criterion 5: Date Format Validation
- **Given** any date field in the payload or headers
- **When** the date is not in "YYYY-MM-DDTHH:MM:SSTZD" format
- **Then** the server should return a `success: false` with `statusCode` indicating a date format error

## Category: Error Handling

### Criterion 1: Missing marketId in Market Update
- **Given** a POST request with `marketsUpdate` payload
- **When** any `marketUpdate` object lacks `marketId`
- **Then** the server should return a `success: false` with `statusCode` and `exceptionDescription` for a missing marketId error

### Criterion 2: Unsupported HTTP Method
- **Given** a request to `[consumerHost]/VDIdataExchange/mmsMarkets/1.1/{requestId}`
- **When** an unsupported HTTP method (e.g., GET) is used
- **Then** the server should return an HTTP 405 Method Not Allowed status and appropriate error message

### Criterion 3: Network Failure Simulation
- **Given** an ongoing connection to `[consumerHost]`
- **When** a network failure occurs, causing a timeout
- **Then** the client should retry the request up to three times before returning a failure response

## Category: Authorization

### Criterion 1: JSON Web Token Required
- **Given** a POST or GET request to any VDI API endpoint
- **When** the request lacks a valid JSON Web Token
- **Then** the server should return an HTTP 401 Unauthorized status

## Category: Boundary or Edge Cases

### Criterion 1: Large Payload Handling
- **Given** a POST request with a large `mmsMarkets` payload
- **When** the payload size exceeds typical limits
- **Then** the server should process the request without timing out, and verbose logging should indicate payload handling

### Criterion 2: Empty marketsRemove Collection
- **Given** a `mmsMarkets` payload with an empty `marketsRemove` collection
- **When** `catalogType` is "Partial"
- **Then** the server should process the payload normally without an error due to an empty removal list

### Criterion 3: Delayed Response Handling
- **Given** a POST request to `[consumerHost]/VDIdataExchange/mmsMarkets/1.1/{requestId}`
- **When** the server takes longer than anticipated to process the request
- **Then** the client should receive a `202 Accepted` indicating that processing is occurring asynchronously
```

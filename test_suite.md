# Test Suite

## Positive Cases

### POS-MMSMARKETS-001: Happy Path
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JSON Web Token in the Authorization header.
- Consumer endpoint for VDI data exchange is reachable.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000001 in the provider system.
- Test market identifiers MKT1001 and MKT1002 are valid for operator BestFamilyVending.
Test Data:
- URL path vdiType=mmsMarkets
- URL path vdiVersion=1.1
- URL path requestId=2bc7ozyzybm1f1mk000000000001
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.providerName="365RetailMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000001"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66afa6"
- vdiHeader.transactionDtm="2026-01-15T10:15:30-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT1001"
- mmsMarkets.marketsUpdate[0].marketName="Headquarters Market A"
- mmsMarkets.marketsUpdate[0].customerId="CUST9001"
- mmsMarkets.marketsUpdate[0].customerName="Acme Headquarters"
- mmsMarkets.marketsUpdate[0].marketLocation="Floor 3 Breakroom"
- mmsMarkets.marketsUpdate[0].marketAddress.name="Acme Headquarters"
- mmsMarkets.marketsUpdate[0].marketAddress.addressLine1="1777 N Kent St"
- mmsMarkets.marketsUpdate[0].marketAddress.city="Arlington"
- mmsMarkets.marketsUpdate[0].marketAddress.state="VA"
- mmsMarkets.marketsUpdate[0].marketAddress.postalCode="22209"
- mmsMarkets.marketsUpdate[0].marketAddress.countryCode="US"
- mmsMarkets.marketsUpdate[1].marketId="MKT1002"
- mmsMarkets.marketsUpdate[1].marketName="Distribution Market B"
- mmsMarkets.marketsUpdate[1].customerId="CUST9002"
- mmsMarkets.marketsUpdate[1].customerName="Acme Distribution"
- mmsMarkets.marketsUpdate[1].devicesCatalogType="Full"
Steps:
- Create a POST request to /VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000001.
- Add Authorization header with a valid bearer JWT.
- Send JSON body containing vdiHeader and mmsMarkets payload exactly as specified.
- Capture synchronous API response.
Expected Result: Response HTTP status is 200 OK and body contains success=true, statusCode=0, requestId populated, correlationId populated, and statusDescription indicating successful receipt/validation of the mmsMarkets transaction.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- VDI API section 1 response contract: success, statusCode, statusDescription, httpStatusCode, requestId, correlationId.
- JSON message section 5.1 header rules: vdiVersion, vdiType, partnerUid, applicationId, operatorId, requestId, correlationId, transactionDtm required.
- mmsMARKETS section 5.4.8: catalogType required; marketUpdate fields marketId, marketName, customerId, customerName required.

### POS-MMSMARKETS-002: Happy Path
Endpoint or Operation: GET /VDIgetState/{requestId}
Preconditions:
- A prior POST /VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000002 was accepted successfully.
- Transaction requestId 2bc7ozyzybm1f1mk000000000002 has completed processing.
- API consumer has a valid JSON Web Token.
Test Data:
- GET path requestId=2bc7ozyzybm1f1mk000000000002
Steps:
- Send GET request to /VDIgetState/2bc7ozyzybm1f1mk000000000002 with valid Authorization header.
- Capture the JSON response.
Expected Result: Response contains vdiTransactionState.requestId="2bc7ozyzybm1f1mk000000000002", vdiTransactionState.vdiType="mmsMarkets", vdiTransactionState.statusCode=0, vdiTransactionState.statusMessage="Success" or equivalent success text, and errorsList is absent or empty.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 2 State Retrieval Success.
- VDIGetState section 4: requestId and vdiType required in vdiTransactionState; statusCode=0 when all data processed successfully; statusMessage required; errorsList optional.

### POS-MMSMARKETS-003: Catalog Processing
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- Market MKT2001 exists and is eligible for incremental update.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000003.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000003"
- vdiHeader.correlationId="2d0d3e0d-5717-4562-b3fc-2c963f66af11"
- vdiHeader.transactionDtm="2026-01-15T11:00:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsRemove[0].marketId="MKT2009"
- mmsMarkets.marketsUpdate[0].marketId="MKT2001"
- mmsMarkets.marketsUpdate[0].marketName="Engineering Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST201"
- mmsMarkets.marketsUpdate[0].customerName="Acme Engineering"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesRemove[0].deviceId="DEV-OLD-01"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceId="DEV-NEW-01"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceType="Kiosk"
Steps:
- Send POST request to /VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000003 with the partial catalog payload.
- Capture API response.
- Call GET /VDIgetState/2bc7ozyzybm1f1mk000000000003 after processing completes.
Expected Result: Initial POST response is accepted with success=true and statusCode=0, and state retrieval later shows vdiTransactionState.statusCode=0 with no processing errors for the partial market update and market removal payload.
Specification Traceability:
- Acceptance Criteria - Happy Path and partial update behavior implied by mmsMarkets schema.
- mmsMARKETS section 5.4.8: catalogType values Full or Partial; marketsRemove only used with Partial; marketsUpdate represents markets to be added or updated; object must have at least one collection either marketsRemove or marketsUpdate.
- mmsMARKETS nested device collections: devicesRemove and devicesUpdate allowed within marketUpdate.

### POS-MMSMARKETS-004: Optional Field Omission
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000004.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000004"
- vdiHeader.correlationId="2d0d3e0d-5717-4562-b3fc-2c963f66af12"
- vdiHeader.transactionDtm="2026-01-15T11:05:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT3001"
- mmsMarkets.marketsUpdate[0].marketName="Annex Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST3001"
- mmsMarkets.marketsUpdate[0].customerName="Acme Annex"
- mmsMarkets.marketsUpdate omitted entirely
- marketUpdate.marketAddress omitted
- marketUpdate.marketLocation omitted
- marketUpdate.connectUrl omitted
- marketUpdate.devicesCatalogType omitted
- marketUpdate.devicesRemove omitted
- marketUpdate.devicesUpdate omitted
Steps:
- Send POST request with only required header fields and required marketUpdate fields, omitting all optional market fields and omitting marketsRemove collection.
- Capture API response.
Expected Result: Response is accepted with success=true and statusCode=0 because omitted optional fields and omitted optional collections are allowed when at least one required collection (marketsUpdate) is present.
Specification Traceability:
- Acceptance Criteria - valid creation/update flow with omitted optional collections.
- JSON message section 5.1 required vs optional header fields.
- mmsMARKETS section 5.4.8: marketsRemove optional, marketsUpdate optional individually but object must have at least one collection; marketAddress, marketLocation, connectUrl, devicesCatalogType, devicesRemove, devicesUpdate are not required.

### POS-MMSMARKETS-005: Nested Device Update
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- Device DEV-100 and DEV-101 are valid devices to associate to market MKT4001.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000005.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000005"
- vdiHeader.correlationId="2d0d3e0d-5717-4562-b3fc-2c963f66af13"
- vdiHeader.transactionDtm="2026-01-15T11:10:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT4001"
- mmsMarkets.marketsUpdate[0].marketName="Manufacturing Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST4001"
- mmsMarkets.marketsUpdate[0].customerName="Acme Manufacturing"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].marketId="MKT4001"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceId="DEV-100"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceType="SmartMarket"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceSN="SN12345"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceModel="SM-900"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceName="Main Cooler"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].lastSyncDtm="2026-01-15T10:55:00-05:00"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].lastTransactionDtm="2026-01-15T10:57:00-05:00"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].catalogDtm="2026-01-15T10:58:00-05:00"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceLocation="East Wall"
- mmsMarkets.marketsUpdate[0].devicesRemove[0].deviceId="DEV-101"
Steps:
- Send POST request with market update containing nested devicesUpdate and devicesRemove collections.
- Capture API response.
- Retrieve processing state using the requestId after completion.
Expected Result: POST response is accepted with success=true and statusCode=0, and GET state shows the market and nested device modifications processed successfully without errors.
Specification Traceability:
- Acceptance Criteria - valid update flow and partial update scenario.
- mmsMARKETS section 5.4.8 nested device collections.
- mmsDEVICES section 5.4.7 reused device object rules within market payload: deviceId and deviceType required for device update; deviceRemove requires deviceId; datetime fields allowed in standard format.

### POS-MMSMARKETS-006: Authorization
Endpoint or Operation: GET /VDIgetState/{requestId}
Preconditions:
- A valid requestId 2bc7ozyzybm1f1mk000000000001 exists in the system.
- API consumer has a non-expired JWT with permission to call VDIgetState.
Test Data:
- Authorization header: Bearer eyJhbGciOi...valid-token
- GET path requestId=2bc7ozyzybm1f1mk000000000001
Steps:
- Send GET request to /VDIgetState/2bc7ozyzybm1f1mk000000000001 with valid JWT.
- Inspect HTTP status and payload.
Expected Result: Server authorizes the request and returns a non-401 response with vdiTransactionState content for the specified requestId.
Specification Traceability:
- Acceptance Criteria - Authorization topic: JSON Web Token Required.
- Authentication section 2: JSON Web Token.
- VDIGetState section 4 endpoint behavior.

## Negative Cases

### NEG-MMSMARKETS-001: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000101.
Test Data:
- vdiHeader.vdiVersion omitted
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000101"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b101"
- vdiHeader.transactionDtm="2026-01-15T12:00:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5001"
- mmsMarkets.marketsUpdate[0].marketName="North Campus Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5001"
- mmsMarkets.marketsUpdate[0].customerName="Acme North Campus"
Steps:
- Send POST request with vdiHeader.vdiVersion missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field vdiVersion is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: vdiVersion required.
- VDI API section 1 response: success=false when initial validation fails.

### NEG-MMSMARKETS-002: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000102.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType omitted
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000102"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b102"
- vdiHeader.transactionDtm="2026-01-15T12:01:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5002"
- mmsMarkets.marketsUpdate[0].marketName="South Campus Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5002"
- mmsMarkets.marketsUpdate[0].customerName="Acme South Campus"
Steps:
- Send POST request with vdiHeader.vdiType missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field vdiType is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: vdiType required and must match payload object type.
- VDI API section 1 response behavior on validation failure.

### NEG-MMSMARKETS-003: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000103.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid omitted
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000103"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b103"
- vdiHeader.transactionDtm="2026-01-15T12:02:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5003"
- mmsMarkets.marketsUpdate[0].marketName="West Campus Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5003"
- mmsMarkets.marketsUpdate[0].customerName="Acme West Campus"
Steps:
- Send POST request with vdiHeader.partnerUid missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field partnerUid is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: partnerUid required GUID.
- VDI API section 1 response behavior on validation failure.

### NEG-MMSMARKETS-004: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000104.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId omitted
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000104"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b104"
- vdiHeader.transactionDtm="2026-01-15T12:03:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5004"
- mmsMarkets.marketsUpdate[0].marketName="R&D Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5004"
- mmsMarkets.marketsUpdate[0].customerName="Acme R&D"
Steps:
- Send POST request with vdiHeader.applicationId missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field applicationId is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: applicationId required.
- VDI API section 1 response behavior on validation failure.

### NEG-MMSMARKETS-005: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000105.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId omitted
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000105"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b105"
- vdiHeader.transactionDtm="2026-01-15T12:04:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5005"
- mmsMarkets.marketsUpdate[0].marketName="Support Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5005"
- mmsMarkets.marketsUpdate[0].customerName="Acme Support"
Steps:
- Send POST request with vdiHeader.operatorId missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field operatorId is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: operatorId required.
- VDI API section 1 response behavior on validation failure.

### NEG-MMSMARKETS-006: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000106.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId omitted
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b106"
- vdiHeader.transactionDtm="2026-01-15T12:05:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5006"
- mmsMarkets.marketsUpdate[0].marketName="Legal Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5006"
- mmsMarkets.marketsUpdate[0].customerName="Acme Legal"
Steps:
- Send POST request with vdiHeader.requestId missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field requestId is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: requestId required.
- VDI API section 1 response behavior on validation failure.

### NEG-MMSMARKETS-007: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000107.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000107"
- vdiHeader.correlationId omitted
- vdiHeader.transactionDtm="2026-01-15T12:06:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5007"
- mmsMarkets.marketsUpdate[0].marketName="HR Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5007"
- mmsMarkets.marketsUpdate[0].customerName="Acme HR"
Steps:
- Send POST request with vdiHeader.correlationId missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field correlationId is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: correlationId required.
- VDI API section 1 response behavior on validation failure.

### NEG-MMSMARKETS-008: Required Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000108.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000108"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b108"
- vdiHeader.transactionDtm omitted
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5008"
- mmsMarkets.marketsUpdate[0].marketName="Finance Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5008"
- mmsMarkets.marketsUpdate[0].customerName="Acme Finance"
Steps:
- Send POST request with vdiHeader.transactionDtm missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required header field transactionDtm is missing.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: transactionDtm required.
- VDI API section 1 response behavior on validation failure.

### NEG-MMSMARKETS-009: Version Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/{vdiVersion}/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000109.
Test Data:
- URL path vdiVersion=1.0
- vdiHeader.vdiVersion="1.0"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000109"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b109"
- vdiHeader.transactionDtm="2026-01-15T12:09:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5009"
- mmsMarkets.marketsUpdate[0].marketName="Ops Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5009"
- mmsMarkets.marketsUpdate[0].customerName="Acme Ops"
Steps:
- Send POST request to /VDIdataExchange/mmsMarkets/1.0/2bc7ozyzybm1f1mk000000000109.
- Capture response.
Expected Result: Response indicates unsupported version with success=false and non-zero statusCode because only vdiVersion 1.1 is supported.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 2 vdiVersion Validation.
- VDI API section 1: vdiVersion currently 1.1 for all types.
- JSON message section 5.1: vdiVersion expected to be same as URL parameter.

### NEG-MMSMARKETS-010: Type Validation
Endpoint or Operation: POST /VDIdataExchange/{vdiType}/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000110.
Test Data:
- URL path vdiType=mmsProducts
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsProducts"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000110"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b110"
- vdiHeader.transactionDtm="2026-01-15T12:10:00-05:00"
- Body object is mmsMarkets, not mmsProducts
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5010"
- mmsMarkets.marketsUpdate[0].marketName="Mismatch Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5010"
- mmsMarkets.marketsUpdate[0].customerName="Acme Mismatch"
Steps:
- Send POST request to /VDIdataExchange/mmsProducts/1.1/2bc7ozyzybm1f1mk000000000110 with mmsMarkets body.
- Capture response.
Expected Result: Response indicates unsupported or mismatched VDI type with success=false and non-zero statusCode because the endpoint/path and header/body type are not mmsMarkets.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 3 vdiType Validation.
- JSON message section 5.1: vdiType must be approved value and must be same as actual data object and URL parameter.
- VDI API section 1 standardized endpoint rules.

### NEG-MMSMARKETS-011: Catalog Type Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000111.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000111"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b111"
- vdiHeader.transactionDtm="2026-01-15T12:11:00-05:00"
- mmsMarkets.catalogType="Delta"
- mmsMarkets.marketsUpdate[0].marketId="MKT5011"
- mmsMarkets.marketsUpdate[0].marketName="Invalid Catalog Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5011"
- mmsMarkets.marketsUpdate[0].customerName="Acme Invalid Catalog"
Steps:
- Send POST request with mmsMarkets.catalogType set to Delta.
- Capture response.
Expected Result: Response indicates invalid catalog type with success=false and non-zero statusCode because catalogType must be Full or Partial.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 4 Catalog Type Validation.
- mmsMARKETS section 5.4.8: catalogType values are Full or Partial only.

### NEG-MMSMARKETS-012: Date Format Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000112.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000112"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b112"
- vdiHeader.transactionDtm="2026/01/15 12:12:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5012"
- mmsMarkets.marketsUpdate[0].marketName="Bad Date Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5012"
- mmsMarkets.marketsUpdate[0].customerName="Acme Bad Date"
Steps:
- Send POST request with transactionDtm using slash-separated date and no timezone offset.
- Capture response.
Expected Result: Response indicates date format validation failure with success=false and non-zero statusCode because transactionDtm does not follow YYYY-MM-DDTHH:MM:SSTZD.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 5 Date Format Validation.
- JSON message section 5.1 transactionDtm format rule.
- Date time fields section 5.3 format YYYY-MM-DDTHH:MM:SSTZD.

### NEG-MMSMARKETS-013: Payload Field Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000113.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000113"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b113"
- vdiHeader.transactionDtm="2026-01-15T12:13:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId omitted
- mmsMarkets.marketsUpdate[0].marketName="Missing ID Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5013"
- mmsMarkets.marketsUpdate[0].customerName="Acme Missing ID"
Steps:
- Send POST request with a marketUpdate object lacking marketId.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode, and exceptionDescription identifies missing marketId in the market update object.
Specification Traceability:
- Acceptance Criteria - Error Handling - Criterion 1 Missing marketId in Market Update.
- mmsMARKETS section 5.4.8: marketId in marketUpdate is required.
- VDI API section 1 details/exceptionDescription behavior for validation failures.

### NEG-MMSMARKETS-014: Payload Structure Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000114.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000114"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b114"
- vdiHeader.transactionDtm="2026-01-15T12:14:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsRemove omitted
- mmsMarkets.marketsUpdate omitted
Steps:
- Send POST request where mmsMarkets contains catalogType but neither marketsRemove nor marketsUpdate.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because mmsMarkets must contain at least one of marketsRemove or marketsUpdate.
Specification Traceability:
- Acceptance Criteria - partial update and collection behavior.
- mmsMARKETS section 5.4.8 note: object must have at least one collection either marketsRemove or marketsUpdate.

### NEG-MMSMARKETS-015: Authorization
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- Consumer endpoint is reachable.
- No Authorization header will be sent.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000115.
Test Data:
- Authorization header omitted
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000115"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b115"
- vdiHeader.transactionDtm="2026-01-15T12:15:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5015"
- mmsMarkets.marketsUpdate[0].marketName="Unauthorized Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5015"
- mmsMarkets.marketsUpdate[0].customerName="Acme Unauthorized"
Steps:
- Send POST request without JWT.
- Capture response.
Expected Result: Server returns HTTP 401 Unauthorized and does not process the mmsMarkets payload.
Specification Traceability:
- Acceptance Criteria - Authorization - Criterion 1 JSON Web Token Required.
- Authentication section 2: JSON Web Token.

### NEG-MMSMARKETS-016: Authorization
Endpoint or Operation: GET /VDIgetState/{requestId}
Preconditions:
- A valid requestId 2bc7ozyzybm1f1mk000000000001 exists.
- Authorization header contains an expired or malformed JWT.
Test Data:
- Authorization header: Bearer expired.invalid.token
- GET path requestId=2bc7ozyzybm1f1mk000000000001
Steps:
- Send GET request to /VDIgetState/2bc7ozyzybm1f1mk000000000001 with invalid JWT.
- Capture response.
Expected Result: Server returns HTTP 401 Unauthorized and does not return transaction state.
Specification Traceability:
- Acceptance Criteria - Authorization - Criterion 1 JSON Web Token Required.
- Authentication section 2: JSON Web Token.

### NEG-MMSMARKETS-017: HTTP Method Validation
Endpoint or Operation: GET /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
Test Data:
- HTTP method=GET
- Path=/VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000117
Steps:
- Send GET request to the data exchange endpoint intended for POST.
- Capture response.
Expected Result: Server returns HTTP 405 Method Not Allowed with an error message indicating the method is unsupported for this endpoint.
Specification Traceability:
- Acceptance Criteria - Error Handling - Criterion 2 Unsupported HTTP Method.
- VDI API section 1 defines data exchange as REST API call with payload submission endpoint; happy path criterion explicitly uses POST.

### NEG-MMSMARKETS-018: Null Handling
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000118.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000118"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b118"
- vdiHeader.transactionDtm="2026-01-15T12:18:00-05:00"
- mmsMarkets.catalogType=null
- mmsMarkets.marketsUpdate[0].marketId="MKT5018"
- mmsMarkets.marketsUpdate[0].marketName="Null Catalog Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5018"
- mmsMarkets.marketsUpdate[0].customerName="Acme Null Catalog"
Steps:
- Send POST request with mmsMarkets.catalogType explicitly null.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because required field catalogType cannot be null and must be Full or Partial.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 4 Catalog Type Validation.
- mmsMARKETS section 5.4.8: catalogType required with allowed values Full or Partial.

### NEG-MMSMARKETS-019: Null Handling
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000119.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000119"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b119"
- vdiHeader.transactionDtm="2026-01-15T12:19:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5019"
- mmsMarkets.marketsUpdate[0].marketName=null
- mmsMarkets.marketsUpdate[0].customerId="CUST5019"
- mmsMarkets.marketsUpdate[0].customerName="Acme Null Market Name"
Steps:
- Send POST request with marketUpdate.marketName set to null.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because marketName is required and cannot be null.
Specification Traceability:
- Acceptance Criteria - field-level required validation derived from mmsMarkets schema.
- mmsMARKETS section 5.4.8: marketName required in marketUpdate.

### NEG-MMSMARKETS-020: Date Format Validation in Nested Objects
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000120.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000120"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b120"
- vdiHeader.transactionDtm="2026-01-15T12:20:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT5020"
- mmsMarkets.marketsUpdate[0].marketName="Nested Date Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5020"
- mmsMarkets.marketsUpdate[0].customerName="Acme Nested Date"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceId="DEV-5020"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceType="Kiosk"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].lastSyncDtm="15-01-2026 12:20:00"
Steps:
- Send POST request with nested device lastSyncDtm not in ISO offset format.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because nested datetime field lastSyncDtm does not match YYYY-MM-DDTHH:MM:SSTZD.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 5 Date Format Validation.
- Date time fields section 5.3 applies to all DateTime fields.
- mmsDEVICES section 5.4.7 includes lastSyncDtm as datetime field allowed inside mmsMarkets nested devicesUpdate.

## Boundary Edge Cases

### EDGE-MMSMARKETS-001: Boundary - Empty Removal Collection
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000201.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000201"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66c201"
- vdiHeader.transactionDtm="2026-01-15T13:00:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsRemove=[]
- mmsMarkets.marketsUpdate[0].marketId="MKT6001"
- mmsMarkets.marketsUpdate[0].marketName="Empty Removal Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST6001"
- mmsMarkets.marketsUpdate[0].customerName="Acme Empty Removal"
Steps:
- Send POST request with catalogType Partial and an explicitly empty marketsRemove array.
- Capture response.
Expected Result: Response is accepted with success=true and statusCode=0 because an empty marketsRemove collection is allowed when marketsUpdate contains at least one market.
Specification Traceability:
- Acceptance Criteria - Boundary or Edge Cases - Criterion 2 Empty marketsRemove Collection.
- mmsMARKETS section 5.4.8: marketsRemove is optional and only used with Partial; object must have at least one collection, which is satisfied by marketsUpdate.

### EDGE-MMSMARKETS-002: Boundary - Large Payload
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- Test environment can generate and transmit a large JSON payload.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000202.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000202"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66c202"
- vdiHeader.transactionDtm="2026-01-15T13:05:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate contains 1000 marketUpdate objects
- Example first object marketId="MKT7000001", marketName="Large Payload Market 0001", customerId="CUST7000001", customerName="Enterprise Site 0001"
- Example last object marketId="MKT7001000", marketName="Large Payload Market 1000", customerId="CUST7001000", customerName="Enterprise Site 1000"
Steps:
- Generate a payload with 1000 marketUpdate objects under mmsMarkets.marketsUpdate.
- Send POST request to /VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000202.
- Measure request/response behavior and observe server processing.
- If response is asynchronous, poll GET /VDIgetState/2bc7ozyzybm1f1mk000000000202 until terminal state.
Expected Result: Server accepts the large payload without client timeout; response is either immediate success (HTTP 200 with success=true, statusCode=0) or asynchronous acceptance (HTTP 202 with tracking requestId), and processing completes without transport-level failure.
Specification Traceability:
- Acceptance Criteria - Boundary or Edge Cases - Criterion 1 Large Payload Handling.
- VDI API section 1 generic response structure.
- mmsMARKETS section 5.4.8 full catalog behavior with marketsUpdate collection.

### EDGE-MMSMARKETS-003: Boundary - Delayed Processing
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId} and GET /VDIgetState/{requestId}
Preconditions:
- API consumer has a valid JWT.
- Test environment can induce slower backend processing, for example by throttling downstream processing queue.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000203.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000203"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66c203"
- vdiHeader.transactionDtm="2026-01-15T13:10:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT8001"
- mmsMarkets.marketsUpdate[0].marketName="Slow Processing Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST8001"
- mmsMarkets.marketsUpdate[0].customerName="Acme Slow Processing"
Steps:
- Send POST request while backend processing delay is enabled.
- Observe initial HTTP response.
- If response returns HTTP 202 Accepted, poll GET /VDIgetState/2bc7ozyzybm1f1mk000000000203 until terminal state is returned.
Expected Result: Initial response is HTTP 202 Accepted when processing is not yet complete, and later GET /VDIgetState returns the final transaction result for the same requestId.
Specification Traceability:
- Acceptance Criteria - Boundary or Edge Cases - Criterion 3 Delayed Response Handling.
- VDIGetState section 4 provides request tracking by requestId for processing state retrieval.

### EDGE-MMSMARKETS-004: Boundary - Maximum Header Length Accepted
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId REQID-12345678901234567890123456789012.
Test Data:
- URL path requestId="REQID-12345678901234567890123456789012"
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.providerName="PPPPPPPPPPPPPPPPPPPPPPPPPPPPPPPP" (32 chars)
- vdiHeader.partnerUid="12345678-1234-1234-1234-1234567890abcdef1234567890abcdef" (64 chars)
- vdiHeader.applicationId="AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA" (32 chars)
- vdiHeader.operatorId="OOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO" (32 chars)
- vdiHeader.requestId="REQID-12345678901234567890123456789012"
- vdiHeader.correlationId="CORRELATION-ID-1234567890-ABCDEFGH-1234567890-ABCDEFGH-1234" (64 chars)
- vdiHeader.transactionDtm="2026-01-15T13:15:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM" (64 chars)
- mmsMarkets.marketsUpdate[0].marketName="NNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNNN" (128 chars)
- mmsMarkets.marketsUpdate[0].customerId="CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC" (64 chars)
- mmsMarkets.marketsUpdate[0].customerName="DDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDD" (128 chars)
Steps:
- Construct payload so all bounded string fields are exactly at their specified maximum lengths.
- Send POST request.
- Capture response.
Expected Result: Response is accepted with success=true and statusCode=0 because fields at exact maximum defined lengths are valid.
Specification Traceability:
- Acceptance Criteria - Boundary coverage of max-length validations.
- VDI API section 1 path and response lengths: vdiType 32, vdiVersion 8, requestId 32 in path.
- JSON message section 5.1 header lengths: providerName 32, partnerUid 64, applicationId 32, operatorId 32, requestId 64, correlationId 64.
- mmsMARKETS section 5.4.8 lengths: marketId 64, marketName 128, customerId 64, customerName 128.

### EDGE-MMSMARKETS-005: Boundary - Maximum Length Violation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000205.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000205"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66c205"
- vdiHeader.transactionDtm="2026-01-15T13:20:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT-12345678901234567890123456789012345678901234567890123456789012345" (65 chars)
- mmsMarkets.marketsUpdate[0].marketName="Length Violation Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST6205"
- mmsMarkets.marketsUpdate[0].customerName="Acme Length Violation"
Steps:
- Send POST request with marketId length 65 where max allowed is 64.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because marketId exceeds the maximum length of 64 characters.
Specification Traceability:
- Acceptance Criteria - Boundary coverage for max-length violations.
- mmsMARKETS section 5.4.8: marketId length 64 required.

### EDGE-MMSMARKETS-006: Boundary - Network Failure Retry
Endpoint or Operation: Client retry behavior for POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- Client application implements retry policy for network timeout failures.
- Test harness can simulate network timeout or dropped connection before receiving HTTP response.
- API consumer has a valid JWT.
- Server supports idempotent handling by requestId or test environment can verify duplicate submission protection.
Test Data:
- requestId="2bc7ozyzybm1f1mk000000000206"
- Network fault injection: timeout on first 3 connection attempts
- POST payload contains valid mmsMarkets full catalog with marketId="MKT6206", marketName="Retry Market", customerId="CUST6206", customerName="Acme Retry"
Steps:
- Configure network simulator to timeout the first three POST attempts for the same requestId.
- Trigger the client operation that submits the mmsMarkets payload.
- Observe client retry count and final client-side outcome.
Expected Result: Client performs exactly 3 retries after timeout events and then returns a failure outcome if no response is received; if a later attempt reaches the server, the requestId is reused for traceability without creating uncontrolled duplicates.
Specification Traceability:
- Acceptance Criteria - Error Handling - Criterion 3 Network Failure Simulation.
- VDI API section 1 requestId uniqueness and request tracking behavior support retry correlation.
- Gap note: retry count and client behavior are acceptance-level requirements, not explicitly defined by the server API specification.

### EDGE-MMSMARKETS-007: Boundary - State Retrieval for Unknown RequestId
Endpoint or Operation: GET /VDIgetState/{requestId}
Preconditions:
- API consumer has a valid JWT.
- RequestId UNKNOWN-REQ-000000000000000000000001 does not exist in provider system.
Test Data:
- GET path requestId=UNKNOWN-REQ-000000000000000000000001
Steps:
- Send GET request to /VDIgetState/UNKNOWN-REQ-000000000000000000000001.
- Capture response.
Expected Result: Response returns a non-success transaction state or equivalent error indication for unknown requestId; requestId in response, if present, matches the queried value.
Specification Traceability:
- Acceptance Criteria - state retrieval behavior robustness.
- VDIGetState section 4 defines response object but does not explicitly define unknown-requestId status code; this test verifies implementation-defined error handling and highlights specification gap.

### EDGE-MMSMARKETS-008: Boundary - Header and Path RequestId Mismatch
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with either requestId in the provider system.
Test Data:
- URL path requestId="PATH-REQ-000000000000000000000001"
- vdiHeader.requestId="BODY-REQ-000000000000000000000001"
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66c208"
- vdiHeader.transactionDtm="2026-01-15T13:30:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT6208"
- mmsMarkets.marketsUpdate[0].marketName="RequestId Mismatch Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST6208"
- mmsMarkets.marketsUpdate[0].customerName="Acme RequestId Mismatch"
Steps:
- Send POST request where URL path requestId and body vdiHeader.requestId differ.
- Capture response.
Expected Result: Request is rejected with success=false and non-zero statusCode because header/body values are expected to match URL parameters for standardized request tracking.
Specification Traceability:
- Acceptance Criteria - concrete validation of request consistency for mmsMarkets submission.
- VDI API section 1 path includes requestId.
- JSON message section 5.1: vdiVersion and vdiType are explicitly expected to match URL parameters; requestId consistency is implied for traceability though not explicitly stated, so this test also documents a specification ambiguity.

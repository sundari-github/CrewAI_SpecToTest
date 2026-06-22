# Revised Test Suite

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
Expected Result: Response HTTP status is 200 OK and body contains success=true, statusCode=0, statusDescription populated, countDetails=0, httpStatusCode populated, requestId populated, and correlationId populated, indicating successful receipt and initial validation of the mmsMarkets transaction.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- Acceptance Criteria - Authorization - Criterion 1 JSON Web Token Required.
- VDI API section 1 response contract: success, statusCode, statusDescription, countDetails, httpStatusCode, requestId, correlationId.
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
Expected Result: Response contains vdiTransactionState.requestId="2bc7ozyzybm1f1mk000000000002", vdiTransactionState.vdiType="mmsMarkets", vdiTransactionState.statusCode=0, and vdiTransactionState.statusMessage="Success" or equivalent success text.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 2 State Retrieval Success.
- Acceptance Criteria - Authorization - Criterion 1 JSON Web Token Required.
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
Expected Result: Initial POST response is HTTP 200 OK with success=true and statusCode=0, and state retrieval later returns vdiTransactionState.statusCode=0 for requestId 2bc7ozyzybm1f1mk000000000003.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- Acceptance Criteria - Happy Path - Criterion 2 State Retrieval Success.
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
- Top-level field vdiHeader.providerName omitted
- Top-level field mmsMarkets.marketsRemove omitted
- Nested field mmsMarkets.marketsUpdate[0].marketAddress omitted
- Nested field mmsMarkets.marketsUpdate[0].marketLocation omitted
- Nested field mmsMarkets.marketsUpdate[0].connectUrl omitted
- Nested field mmsMarkets.marketsUpdate[0].devicesCatalogType omitted
- Nested field mmsMarkets.marketsUpdate[0].devicesRemove omitted
- Nested field mmsMarkets.marketsUpdate[0].devicesUpdate omitted
Steps:
- Send POST request with only required header fields and required marketUpdate fields, omitting optional providerName and optional market fields.
- Capture API response.
Expected Result: Response is HTTP 200 OK with success=true and statusCode=0 because omitted optional fields and omitted optional collections are allowed when marketsUpdate is present.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- JSON message section 5.1 required vs optional header fields: providerName is optional.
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
Expected Result: POST response is HTTP 200 OK with success=true and statusCode=0, and GET state later returns vdiTransactionState.statusCode=0 for the same requestId.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- Acceptance Criteria - Happy Path - Criterion 2 State Retrieval Success.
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
Expected Result: Server returns HTTP 200 OK and a vdiTransactionState object for requestId 2bc7ozyzybm1f1mk000000000001.
Specification Traceability:
- Acceptance Criteria - Authorization - Criterion 1 JSON Web Token Required.
- Acceptance Criteria - Happy Path - Criterion 2 State Retrieval Success.
- Authentication section 2: JSON Web Token.
- VDIGetState section 4 endpoint behavior.

### POS-MMSMARKETS-007: Response Contract
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000007.
Test Data:
- URL path requestId=2bc7ozyzybm1f1mk000000000007
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.providerName="365RetailMarkets"
- vdiHeader.partnerUid="11111111-2222-3333-4444-555555555555"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000007"
- vdiHeader.correlationId="aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"
- vdiHeader.transactionDtm="2026-01-15T11:15:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT7001"
- mmsMarkets.marketsUpdate[0].marketName="Response Contract Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST7001"
- mmsMarkets.marketsUpdate[0].customerName="Acme Response Contract"
Steps:
- Send POST request to /VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000007.
- Capture the HTTP response status and full response body.
- Verify each top-level response field defined by the standard response contract.
Expected Result: Response body contains all standard top-level fields success, statusCode, statusDescription, countDetails, httpStatusCode, requestId, and correlationId, with success=true, statusCode=0, countDetails=0, requestId not empty, and correlationId not empty.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- VDI API section 1 response contract: success, statusCode, statusDescription, exceptionDescription, countDetails, details, httpStatusCode, requestId, correlationId.

### POS-MMSMARKETS-008: State Retrieval With No errorsList
Endpoint or Operation: GET /VDIgetState/{requestId}
Preconditions:
- A prior POST /VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000008 was accepted successfully.
- Transaction requestId 2bc7ozyzybm1f1mk000000000008 has fully completed without item-level failures.
- API consumer has a valid JWT.
Test Data:
- GET path requestId=2bc7ozyzybm1f1mk000000000008
Steps:
- Send GET request to /VDIgetState/2bc7ozyzybm1f1mk000000000008 with valid JWT.
- Capture response body.
- Inspect the vdiTransactionState object.
Expected Result: Response contains vdiTransactionState.statusCode=0 and errorsList is absent.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 2 State Retrieval Success.
- VDIGetState section 4: errorsList is optional and may be omitted when there are no failed entities.

### POS-MMSMARKETS-009: Address Object Handling
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000009.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="aaaaaaaa-1111-2222-3333-bbbbbbbbbbbb"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000009"
- vdiHeader.correlationId="99999999-8888-7777-6666-555555555555"
- vdiHeader.transactionDtm="2026-01-15T11:20:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT9001"
- mmsMarkets.marketsUpdate[0].marketName="Address Coverage Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST9001"
- mmsMarkets.marketsUpdate[0].customerName="Acme Address Coverage"
- mmsMarkets.marketsUpdate[0].marketAddress.name="Acme Address Coverage"
- mmsMarkets.marketsUpdate[0].marketAddress.addressLine1="100 Main Street"
- mmsMarkets.marketsUpdate[0].marketAddress.addressLine2="Suite 200"
- mmsMarkets.marketsUpdate[0].marketAddress.addressLine3="Building C"
- mmsMarkets.marketsUpdate[0].marketAddress.city="Arlington"
- mmsMarkets.marketsUpdate[0].marketAddress.state="VA"
- mmsMarkets.marketsUpdate[0].marketAddress.postalCode="22209"
- mmsMarkets.marketsUpdate[0].marketAddress.subdivisionCode="VA-ARL"
- mmsMarkets.marketsUpdate[0].marketAddress.countryCode="US"
Steps:
- Send POST request with all documented marketAddress fields populated.
- Capture response.
Expected Result: Response is HTTP 200 OK with success=true and statusCode=0, showing the populated optional marketAddress object is accepted.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- mmsMARKETS section 5.4.8 marketAddress object allowed on marketUpdate.
- address object fields in section 5.4.8: name, addressLine1, addressLine2, addressLine3, city, state, postalCode, subdivisionCode, countryCode.

### POS-MMSMARKETS-010: Optional connectUrl Handling
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000010.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="12121212-3434-5656-7878-909090909090"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000010"
- vdiHeader.correlationId="10101010-2020-3030-4040-505050505050"
- vdiHeader.transactionDtm="2026-01-15T11:25:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT10010"
- mmsMarkets.marketsUpdate[0].marketName="Connect URL Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST10010"
- mmsMarkets.marketsUpdate[0].customerName="Acme Connect URL"
- mmsMarkets.marketsUpdate[0].connectUrl="https://mms.example.com/connect/MKT10010"
Steps:
- Send POST request with marketUpdate.connectUrl populated.
- Capture response.
Expected Result: Response is HTTP 200 OK with success=true and statusCode=0, showing connectUrl is accepted when provided.
Specification Traceability:
- Acceptance Criteria - Happy Path - Criterion 1 Market Update Success.
- mmsMARKETS section 5.4.8: connectUrl is an allowed optional field on marketUpdate.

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
- URL path vdiType=mmsUnknownType
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsUnknownType"
- vdiHeader.partnerUid="er4t5f64-4545-9234-a3ac-2c943f66afa6"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000110"
- vdiHeader.correlationId="3fa85f64-5717-4562-b3fc-2c963f66b110"
- vdiHeader.transactionDtm="2026-01-15T12:10:00-05:00"
- Top-level body object name=mmsUnknownType
- mmsUnknownType.catalogType="Full"
Steps:
- Send POST request to /VDIdataExchange/mmsUnknownType/1.1/2bc7ozyzybm1f1mk000000000110.
- Capture response.
Expected Result: Response indicates unsupported VDI type with success=false and non-zero statusCode because mmsUnknownType is not an approved VDI type.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 3 vdiType Validation.
- JSON message section 5.1: vdiType must be one of the approved values.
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
- Capture response body including top-level and detail-level error structures.
Expected Result: Response indicates validation failure with success=false, non-zero statusCode, countDetails greater than or equal to 1, and at least one details entry with success=false and exceptionDescription identifying missing marketId in the market update object.
Specification Traceability:
- Acceptance Criteria - Error Handling - Criterion 1 Missing marketId in Market Update.
- VDI API section 1 details object: contextId, success, statusCode, statusDescription, exceptionDescription.
- mmsMARKETS section 5.4.8: marketId in marketUpdate is required.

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
- Acceptance Criteria - Validation - Criterion topic: payload structure must comply with mmsMarkets schema.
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
- Acceptance Criteria - Validation - Criterion topic: required marketUpdate fields must be present and valid.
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

### NEG-MMSMARKETS-021: Required Market Field Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000121.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="22222222-3333-4444-5555-666666666666"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000121"
- vdiHeader.correlationId="12121212-1212-1212-1212-121212121212"
- vdiHeader.transactionDtm="2026-01-15T12:21:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5121"
- mmsMarkets.marketsUpdate[0].marketName omitted
- mmsMarkets.marketsUpdate[0].customerId="CUST5121"
- mmsMarkets.marketsUpdate[0].customerName="Acme Missing MarketName"
Steps:
- Send POST request with marketUpdate.marketName missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because marketName is required in marketUpdate.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: required mmsMarkets payload fields.
- mmsMARKETS section 5.4.8: marketName required in marketUpdate.

### NEG-MMSMARKETS-022: Required Market Field Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000122.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="33333333-4444-5555-6666-777777777777"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000122"
- vdiHeader.correlationId="12212212-1221-1221-1221-122122122122"
- vdiHeader.transactionDtm="2026-01-15T12:22:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5122"
- mmsMarkets.marketsUpdate[0].marketName="Missing CustomerId Market"
- mmsMarkets.marketsUpdate[0].customerId omitted
- mmsMarkets.marketsUpdate[0].customerName="Acme Missing CustomerId"
Steps:
- Send POST request with marketUpdate.customerId missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because customerId is required in marketUpdate.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: required mmsMarkets payload fields.
- mmsMARKETS section 5.4.8: customerId required in marketUpdate.

### NEG-MMSMARKETS-023: Required Market Field Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000123.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="44444444-5555-6666-7777-888888888888"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000123"
- vdiHeader.correlationId="12312312-1231-1231-1231-123123123123"
- vdiHeader.transactionDtm="2026-01-15T12:23:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5123"
- mmsMarkets.marketsUpdate[0].marketName="Missing CustomerName Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5123"
- mmsMarkets.marketsUpdate[0].customerName omitted
Steps:
- Send POST request with marketUpdate.customerName missing.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because customerName is required in marketUpdate.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: required mmsMarkets payload fields.
- mmsMARKETS section 5.4.8: customerName required in marketUpdate.

### NEG-MMSMARKETS-024: Required Removal Field Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000124.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="55555555-6666-7777-8888-999999999999"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000124"
- vdiHeader.correlationId="12412412-1241-1241-1241-124124124124"
- vdiHeader.transactionDtm="2026-01-15T12:24:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsRemove[0].marketId omitted
Steps:
- Send POST request with marketsRemove entry lacking marketId.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because marketId is required in marketRemove.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: required mmsMarkets payload fields.
- mmsMARKETS section 5.4.8: marketRemove.marketId required.

### NEG-MMSMARKETS-025: Nested Device Catalog Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000125.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="66666666-7777-8888-9999-aaaaaaaaaaaa"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000125"
- vdiHeader.correlationId="12512512-1251-1251-1251-125125125125"
- vdiHeader.transactionDtm="2026-01-15T12:25:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT5125"
- mmsMarkets.marketsUpdate[0].marketName="Invalid Nested Devices Catalog Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5125"
- mmsMarkets.marketsUpdate[0].customerName="Acme Invalid Nested Devices Catalog"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Delta"
Steps:
- Send POST request with devicesCatalogType set to Delta inside marketUpdate.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because devicesCatalogType must be Full or Partial when provided.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: allowed values for catalog type fields.
- mmsMARKETS section 5.4.8: devicesCatalogType values are Full or Partial.

### NEG-MMSMARKETS-026: Nested Device Required Field Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000126.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="77777777-8888-9999-aaaa-bbbbbbbbbbbb"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000126"
- vdiHeader.correlationId="12612612-1261-1261-1261-126126126126"
- vdiHeader.transactionDtm="2026-01-15T12:26:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT5126"
- mmsMarkets.marketsUpdate[0].marketName="Missing DeviceId Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5126"
- mmsMarkets.marketsUpdate[0].customerName="Acme Missing DeviceId"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceId omitted
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceType="Kiosk"
Steps:
- Send POST request with devicesUpdate entry lacking deviceId.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because deviceId is required in nested devicesUpdate.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: nested object required fields.
- mmsDEVICES section 5.4.7 reused under mmsMARKETS: deviceId required for device update.

### NEG-MMSMARKETS-027: Nested Device Required Field Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000127.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="88888888-9999-aaaa-bbbb-cccccccccccc"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000127"
- vdiHeader.correlationId="12712712-1271-1271-1271-127127127127"
- vdiHeader.transactionDtm="2026-01-15T12:27:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT5127"
- mmsMarkets.marketsUpdate[0].marketName="Missing DeviceType Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5127"
- mmsMarkets.marketsUpdate[0].customerName="Acme Missing DeviceType"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceId="DEV-5127"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceType omitted
Steps:
- Send POST request with devicesUpdate entry lacking deviceType.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because deviceType is required in nested devicesUpdate.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: nested object required fields.
- mmsDEVICES section 5.4.7 reused under mmsMARKETS: deviceType required for device update.

### NEG-MMSMARKETS-028: Nested Device Removal Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000128.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="99999999-aaaa-bbbb-cccc-dddddddddddd"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000128"
- vdiHeader.correlationId="12812812-1281-1281-1281-128128128128"
- vdiHeader.transactionDtm="2026-01-15T12:28:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT5128"
- mmsMarkets.marketsUpdate[0].marketName="Missing Device Remove Id Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5128"
- mmsMarkets.marketsUpdate[0].customerName="Acme Missing Device Remove Id"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesRemove[0].deviceId omitted
Steps:
- Send POST request with devicesRemove entry lacking deviceId.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because deviceId is required in nested devicesRemove.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: nested object required fields.
- mmsDEVICES section 5.4.7 reused under mmsMARKETS: deviceRemove requires deviceId.

### NEG-MMSMARKETS-029: Path and Header Consistency Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000129.
Test Data:
- URL path vdiType=mmsMarkets
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsProducts"
- vdiHeader.partnerUid="aaaaaaaa-bbbb-cccc-dddd-111111111111"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000129"
- vdiHeader.correlationId="12912912-1291-1291-1291-129129129129"
- vdiHeader.transactionDtm="2026-01-15T12:29:00-05:00"
- Top-level body object name=mmsMarkets
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5129"
- mmsMarkets.marketsUpdate[0].marketName="Type Mismatch Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5129"
- mmsMarkets.marketsUpdate[0].customerName="Acme Type Mismatch"
Steps:
- Send POST request where the URL vdiType is mmsMarkets but vdiHeader.vdiType is mmsProducts.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because vdiHeader.vdiType must match the URL vdiType.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 3 vdiType Validation.
- JSON message section 5.1: vdiType is expected to be same as URL parameters.

### NEG-MMSMARKETS-030: Path and Header Consistency Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000130.
Test Data:
- URL path vdiVersion=1.1
- vdiHeader.vdiVersion="1.0"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="bbbbbbbb-cccc-dddd-eeee-222222222222"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000130"
- vdiHeader.correlationId="13013013-1301-1301-1301-130130130130"
- vdiHeader.transactionDtm="2026-01-15T12:30:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5130"
- mmsMarkets.marketsUpdate[0].marketName="Version Mismatch Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5130"
- mmsMarkets.marketsUpdate[0].customerName="Acme Version Mismatch"
Steps:
- Send POST request where the URL vdiVersion is 1.1 but vdiHeader.vdiVersion is 1.0.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because vdiHeader.vdiVersion must match the URL vdiVersion and only 1.1 is supported.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 2 vdiVersion Validation.
- JSON message section 5.1: vdiVersion expected to be same as URL parameters.
- VDI API section 1: currently 1.1 for all types.

### NEG-MMSMARKETS-031: Body Object Consistency Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000131.
Test Data:
- URL path vdiType=mmsMarkets
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="cccccccc-dddd-eeee-ffff-333333333333"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000131"
- vdiHeader.correlationId="13113113-1311-1311-1311-131131131131"
- vdiHeader.transactionDtm="2026-01-15T12:31:00-05:00"
- Top-level body object name=mmsProducts
- mmsProducts[0].productId="P-131"
Steps:
- Send POST request to the mmsMarkets endpoint where vdiHeader.vdiType is mmsMarkets but the body object is mmsProducts.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because the top-level body object must match vdiHeader.vdiType mmsMarkets.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 3 vdiType Validation.
- JSON message section 5.1: [VDI JSON OBJECT] must match the type defined by VDIType element above.

### NEG-MMSMARKETS-032: Required Request Tracking Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with either requestId in the provider system.
Test Data:
- URL path requestId="PATH-REQ-000000000000000000000001"
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="dddddddd-eeee-ffff-0000-444444444444"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="BODY-REQ-000000000000000000000001"
- vdiHeader.correlationId="13213213-1321-1321-1321-132132132132"
- vdiHeader.transactionDtm="2026-01-15T12:32:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5132"
- mmsMarkets.marketsUpdate[0].marketName="RequestId Mismatch Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5132"
- mmsMarkets.marketsUpdate[0].customerName="Acme RequestId Mismatch"
Steps:
- Send POST request where URL path requestId and vdiHeader.requestId differ.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because the request tracking identifiers in the URL path and vdiHeader do not match.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: request tracking consistency for submission.
- VDI API section 1 standardized endpoint includes requestId.
- JSON message section 5.1: requestId is required in vdiHeader and is used for tracking the transaction.

### NEG-MMSMARKETS-033: GUID Format Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000133.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="not-a-guid"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000133"
- vdiHeader.correlationId="13313313-1331-1331-1331-133133133133"
- vdiHeader.transactionDtm="2026-01-15T12:33:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5133"
- mmsMarkets.marketsUpdate[0].marketName="Invalid PartnerUid Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5133"
- mmsMarkets.marketsUpdate[0].customerName="Acme Invalid PartnerUid"
Steps:
- Send POST request with partnerUid value not-a-guid.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because partnerUid must be a GUID-format value.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation includes partnerUid as a required header field.
- JSON message section 5.1: partnerUid type GUID, required.

### NEG-MMSMARKETS-034: GUID Format Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000134.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="eeeeeeee-ffff-0000-1111-555555555555"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000134"
- vdiHeader.correlationId="bad-correlation-id"
- vdiHeader.transactionDtm="2026-01-15T12:34:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5134"
- mmsMarkets.marketsUpdate[0].marketName="Invalid CorrelationId Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5134"
- mmsMarkets.marketsUpdate[0].customerName="Acme Invalid CorrelationId"
Steps:
- Send POST request with correlationId value bad-correlation-id.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because correlationId must be a GUID or unique UUID-style value.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation includes correlationId as a required header field.
- JSON message section 5.1: correlationId GUID required.

### NEG-MMSMARKETS-035: Catalog Type Exact Value Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000135.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="ffffffff-0000-1111-2222-666666666666"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000135"
- vdiHeader.correlationId="13513513-1351-1351-1351-135135135135"
- vdiHeader.transactionDtm="2026-01-15T12:35:00-05:00"
- mmsMarkets.catalogType="FULL"
- mmsMarkets.marketsUpdate[0].marketId="MKT5135"
- mmsMarkets.marketsUpdate[0].marketName="Uppercase Catalog Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5135"
- mmsMarkets.marketsUpdate[0].customerName="Acme Uppercase Catalog"
Steps:
- Send POST request with mmsMarkets.catalogType set to FULL in uppercase.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because catalogType must exactly equal Full or Partial.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 4 Catalog Type Validation.
- mmsMARKETS section 5.4.8: catalogType values are Full or Partial only.

### NEG-MMSMARKETS-036: Catalog Type Exact Value Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000136.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="00000000-1111-2222-3333-777777777777"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000136"
- vdiHeader.correlationId="13613613-1361-1361-1361-136136136136"
- vdiHeader.transactionDtm="2026-01-15T12:36:00-05:00"
- mmsMarkets.catalogType=" Full "
- mmsMarkets.marketsUpdate[0].marketId="MKT5136"
- mmsMarkets.marketsUpdate[0].marketName="Whitespace Catalog Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5136"
- mmsMarkets.marketsUpdate[0].customerName="Acme Whitespace Catalog"
Steps:
- Send POST request with mmsMarkets.catalogType padded with spaces.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because catalogType must exactly equal Full or Partial without leading or trailing spaces.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 4 Catalog Type Validation.
- mmsMARKETS section 5.4.8: catalogType values are Full or Partial only.

### NEG-MMSMARKETS-037: Date Format Validation in Nested Objects
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000137.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="11111111-2222-3333-4444-888888888888"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000137"
- vdiHeader.correlationId="13713713-1371-1371-1371-137137137137"
- vdiHeader.transactionDtm="2026-01-15T12:37:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT5137"
- mmsMarkets.marketsUpdate[0].marketName="Bad lastTransactionDtm Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5137"
- mmsMarkets.marketsUpdate[0].customerName="Acme Bad lastTransactionDtm"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceId="DEV-5137"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceType="Kiosk"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].lastTransactionDtm="2026-01-15 12:37:00"
Steps:
- Send POST request with nested lastTransactionDtm missing the T separator and timezone offset.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because lastTransactionDtm does not match YYYY-MM-DDTHH:MM:SSTZD.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 5 Date Format Validation.
- Date time fields section 5.3 applies to all DateTime fields.
- mmsDEVICES section 5.4.7 includes lastTransactionDtm as datetime field.

### NEG-MMSMARKETS-038: Date Format Validation in Nested Objects
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000138.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="22222222-3333-4444-5555-999999999999"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000138"
- vdiHeader.correlationId="13813813-1381-1381-1381-138138138138"
- vdiHeader.transactionDtm="2026-01-15T12:38:00-05:00"
- mmsMarkets.catalogType="Partial"
- mmsMarkets.marketsUpdate[0].marketId="MKT5138"
- mmsMarkets.marketsUpdate[0].marketName="Bad catalogDtm Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5138"
- mmsMarkets.marketsUpdate[0].customerName="Acme Bad catalogDtm"
- mmsMarkets.marketsUpdate[0].devicesCatalogType="Partial"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceId="DEV-5138"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].deviceType="Kiosk"
- mmsMarkets.marketsUpdate[0].devicesUpdate[0].catalogDtm="01/15/2026T12:38:00-05:00"
Steps:
- Send POST request with nested catalogDtm using MM/DD/YYYY instead of YYYY-MM-DD.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because catalogDtm does not match YYYY-MM-DDTHH:MM:SSTZD.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 5 Date Format Validation.
- Date time fields section 5.3 applies to all DateTime fields.
- mmsDEVICES section 5.4.7 includes catalogDtm as datetime field.

### NEG-MMSMARKETS-039: Malformed JSON Handling
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000139.
Test Data:
- HTTP header Content-Type=application/json
- Request body text ends with an extra trailing comma after "customerName":"Acme Parse Error", causing invalid JSON syntax
- URL path requestId=2bc7ozyzybm1f1mk000000000139
Steps:
- Send POST request with syntactically invalid JSON payload.
- Capture response.
- If the implementation accepts asynchronously, call GET /VDIgetState/2bc7ozyzybm1f1mk000000000139 after the request is recorded.
Expected Result: Request is rejected with success=false and non-zero statusCode because payload parsing failed.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion topic: payload must be valid JSON and pass initial validation.
- VDIGetState section 4: payload parsing failed or critical error returns non-zero statusCode.
- VDI API section 1: success=false when data did not pass initial validation.

### NEG-MMSMARKETS-040: Missing Top-Level Object Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000140.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="33333333-4444-5555-6666-aaaaaaaaaaaa"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000140"
- vdiHeader.correlationId="14014014-1401-1401-1401-140140140140"
- vdiHeader.transactionDtm="2026-01-15T12:40:00-05:00"
- Top-level field mmsMarkets omitted
Steps:
- Send POST request containing vdiHeader only and no mmsMarkets payload object.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because the top-level mmsMarkets payload object is required for vdiType mmsMarkets.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 3 vdiType Validation.
- JSON message section 5.1: [VDI JSON OBJECT] is required and must match the type defined by vdiType.

### NEG-MMSMARKETS-041: Missing Top-Level Header Validation
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000141.
Test Data:
- Top-level field vdiHeader omitted
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT5141"
- mmsMarkets.marketsUpdate[0].marketName="Missing Header Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST5141"
- mmsMarkets.marketsUpdate[0].customerName="Acme Missing Header"
Steps:
- Send POST request containing mmsMarkets but no vdiHeader object.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because vdiHeader is required for all VDI transactions.
Specification Traceability:
- Acceptance Criteria - Validation - Criterion 1 Required Header Fields Validation.
- JSON message section 5.1: vdiHeader JSON object is required for all VDI transactions.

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
- mmsMarkets.marketsUpdate contains exactly 1000 marketUpdate objects with unique marketId values MKT7000001 through MKT7001000
- Example first object: marketId="MKT7000001", marketName="Large Payload Market 0001", customerId="CUST7000001", customerName="Enterprise Site 0001"
- Example last object: marketId="MKT7001000", marketName="Large Payload Market 1000", customerId="CUST7001000", customerName="Enterprise Site 1000"
Steps:
- Generate a payload with exactly 1000 marketUpdate objects under mmsMarkets.marketsUpdate.
- Send POST request to /VDIdataExchange/mmsMarkets/1.1/2bc7ozyzybm1f1mk000000000202.
- Measure request/response behavior and observe server processing.
Expected Result: Server returns an HTTP response without client-side timeout for the 1000-market payload.
Specification Traceability:
- Acceptance Criteria - Boundary or Edge Cases - Criterion 1 Large Payload Handling.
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
Expected Result: Initial response is HTTP 202 Accepted when processing is not yet complete.
Specification Traceability:
- Acceptance Criteria - Boundary or Edge Cases - Criterion 3 Delayed Response Handling.
- VDIGetState section 4 provides request tracking by requestId for processing state retrieval.
- Traceability note: HTTP 202 behavior is acceptance-criteria-driven and is not explicitly defined in the VDI specification text.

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
Test Data:
- requestId="2bc7ozyzybm1f1mk000000000206"
- Network fault injection: timeout on first 3 connection attempts
- POST payload contains valid mmsMarkets full catalog with marketId="MKT6206", marketName="Retry Market", customerId="CUST6206", customerName="Acme Retry"
Steps:
- Configure network simulator to timeout the first three POST attempts for the same requestId.
- Trigger the client operation that submits the mmsMarkets payload.
- Observe client retry count and final client-side outcome.
Expected Result: Client performs exactly 3 retries after timeout events and then returns a failure outcome when no HTTP response is received.
Specification Traceability:
- Acceptance Criteria - Error Handling - Criterion 3 Network Failure Simulation.
- Traceability note: this is client-side retry behavior required by the acceptance criteria and is not defined by the server API specification.

### EDGE-MMSMARKETS-007: Boundary - Maximum Length Violation marketName
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000207.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="77777777-0000-1111-2222-333333333333"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000207"
- vdiHeader.correlationId="20720720-7207-7207-7207-207207207207"
- vdiHeader.transactionDtm="2026-01-15T13:25:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT6207"
- mmsMarkets.marketsUpdate[0].marketName="XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX" (129 chars)
- mmsMarkets.marketsUpdate[0].customerId="CUST6207"
- mmsMarkets.marketsUpdate[0].customerName="Acme Too Long MarketName"
Steps:
- Send POST request with marketName length 129 where max allowed is 128.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because marketName exceeds the maximum length of 128 characters.
Specification Traceability:
- Acceptance Criteria - Boundary coverage for max-length violations.
- mmsMARKETS section 5.4.8: marketName length 128 required field.

### EDGE-MMSMARKETS-008: Boundary - Maximum Length Violation customerId
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000208.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="88888888-1111-2222-3333-444444444444"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000208"
- vdiHeader.correlationId="20820820-8208-8208-8208-208208208208"
- vdiHeader.transactionDtm="2026-01-15T13:26:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT6208"
- mmsMarkets.marketsUpdate[0].marketName="Too Long CustomerId Market"
- mmsMarkets.marketsUpdate[0].customerId="CCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCCC" (65 chars)
- mmsMarkets.marketsUpdate[0].customerName="Acme Too Long CustomerId"
Steps:
- Send POST request with customerId length 65 where max allowed is 64.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because customerId exceeds the maximum length of 64 characters.
Specification Traceability:
- Acceptance Criteria - Boundary coverage for max-length violations.
- mmsMARKETS section 5.4.8: customerId length 64 required field.

### EDGE-MMSMARKETS-009: Boundary - Maximum Length Violation customerName
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000209.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="99999999-2222-3333-4444-555555555555"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000209"
- vdiHeader.correlationId="20920920-9209-9209-9209-209209209209"
- vdiHeader.transactionDtm="2026-01-15T13:27:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT6209"
- mmsMarkets.marketsUpdate[0].marketName="Too Long CustomerName Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST6209"
- mmsMarkets.marketsUpdate[0].customerName="YYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYYY" (129 chars)
Steps:
- Send POST request with customerName length 129 where max allowed is 128.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because customerName exceeds the maximum length of 128 characters.
Specification Traceability:
- Acceptance Criteria - Boundary coverage for max-length violations.
- mmsMARKETS section 5.4.8: customerName length 128 required field.

### EDGE-MMSMARKETS-010: Boundary - Maximum Length Violation applicationId
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000210.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="10101010-2222-3333-4444-666666666666"
- vdiHeader.applicationId="APPAPPAPPAPPAPPAPPAPPAPPAPPAPPAPP" (33 chars)
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000210"
- vdiHeader.correlationId="21021021-0210-0210-0210-210210210210"
- vdiHeader.transactionDtm="2026-01-15T13:28:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT6210"
- mmsMarkets.marketsUpdate[0].marketName="Too Long ApplicationId Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST6210"
- mmsMarkets.marketsUpdate[0].customerName="Acme Too Long ApplicationId"
Steps:
- Send POST request with applicationId length 33 where max allowed is 32.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because applicationId exceeds the maximum length of 32 characters.
Specification Traceability:
- Acceptance Criteria - Boundary coverage for max-length violations.
- JSON message section 5.1: applicationId length 32 required field.

### EDGE-MMSMARKETS-011: Boundary - Maximum Length Violation operatorId
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000211.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="11111111-3333-4444-5555-777777777777"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="OPERATOR-IDENTIFIER-LENGTH-THIRTY3" (33 chars)
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000211"
- vdiHeader.correlationId="21121121-1211-1211-1211-211211211211"
- vdiHeader.transactionDtm="2026-01-15T13:29:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT6211"
- mmsMarkets.marketsUpdate[0].marketName="Too Long OperatorId Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST6211"
- mmsMarkets.marketsUpdate[0].customerName="Acme Too Long OperatorId"
Steps:
- Send POST request with operatorId length 33 where max allowed is 32.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because operatorId exceeds the maximum length of 32 characters.
Specification Traceability:
- Acceptance Criteria - Boundary coverage for max-length violations.
- JSON message section 5.1: operatorId length 32 required field.

### EDGE-MMSMARKETS-012: Boundary - Maximum Length Violation correlationId
Endpoint or Operation: POST /VDIdataExchange/mmsMarkets/1.1/{requestId}
Preconditions:
- API consumer has a valid JWT.
- No prior transaction exists with requestId 2bc7ozyzybm1f1mk000000000212.
Test Data:
- vdiHeader.vdiVersion="1.1"
- vdiHeader.vdiType="mmsMarkets"
- vdiHeader.partnerUid="12121212-3434-5656-7878-888888888888"
- vdiHeader.applicationId="MarketSyncApp"
- vdiHeader.operatorId="BestFamilyVending"
- vdiHeader.requestId="2bc7ozyzybm1f1mk000000000212"
- vdiHeader.correlationId="CORRELATION-1234567890-1234567890-1234567890-1234567890-EXTRA" (65 chars)
- vdiHeader.transactionDtm="2026-01-15T13:30:00-05:00"
- mmsMarkets.catalogType="Full"
- mmsMarkets.marketsUpdate[0].marketId="MKT6212"
- mmsMarkets.marketsUpdate[0].marketName="Too Long CorrelationId Market"
- mmsMarkets.marketsUpdate[0].customerId="CUST6212"
- mmsMarkets.marketsUpdate[0].customerName="Acme Too Long CorrelationId"
Steps:
- Send POST request with correlationId length 65 where max allowed is 64.
- Capture response.
Expected Result: Response indicates validation failure with success=false and non-zero statusCode because correlationId exceeds the maximum length of 64 characters.
Specification Traceability:
- Acceptance Criteria - Boundary coverage for max-length violations.
- JSON message section 5.1: correlationId length 64 required field.
